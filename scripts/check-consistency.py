#!/usr/bin/env python3
"""Check that the organization profile and status board match reality.

Fails when:
  * a github.com/<org>/<repo> link points at a repository that does not exist;
  * a relative link points at a file that is not in this repository;
  * a template=NAME.yml link names an issue template that does not exist;
  * a public, non-archived repository of the organization is missing from the profile index.
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request

ORG = os.environ.get('ORG', 'iotdb-ecosystem')
TOKEN = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN') or ''
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = ['profile/README.md', 'WISHLIST.md']

ORG_LINK = re.compile(r'https://github\.com/%s/([A-Za-z0-9_.-]+)' % re.escape(ORG))
MD_LINK = re.compile(r'\]\(([^)\s]+)\)')
TEMPLATE_LINK = re.compile(r'template=([A-Za-z0-9_.-]+\.yml)')


def api(path):
    headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'org-consistency-check'}
    if TOKEN:
        headers['Authorization'] = 'Bearer ' + TOKEN
    req = urllib.request.Request('https://api.github.com' + path, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read().decode())
    except urllib.error.HTTPError as exc:
        return exc.code, None
    except urllib.error.URLError as exc:
        return 0, None


def read(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as handle:
        return handle.read()


def main():
    errors = []
    checked_links = 0
    referenced = set()

    for doc in DOCS:
        text = read(doc)
        for name in ORG_LINK.findall(text):
            referenced.add(name)
        base = os.path.dirname(os.path.join(ROOT, doc))
        for target in MD_LINK.findall(text):
            checked_links += 1
            template = TEMPLATE_LINK.search(target)
            if template:
                template_path = os.path.join(ROOT, 'ISSUE_TEMPLATE', template.group(1))
                if not os.path.exists(template_path):
                    errors.append('%s: template link points at a missing ISSUE_TEMPLATE/%s' % (doc, template.group(1)))
            if target.startswith('#'):
                continue
            if target.startswith('/'):
                continue
            if target.startswith(('http://', 'https://', 'mailto:')):
                continue
            rel_path = target.split('#', 1)[0]
            if not rel_path:
                continue
            if not os.path.exists(os.path.normpath(os.path.join(base, rel_path))):
                errors.append('%s: relative link %s does not exist' % (doc, target))

    for name in sorted(referenced):
        status, _ = api('/repos/%s/%s' % (ORG, name))
        if status != 200:
            errors.append('%s/%s is linked from the docs but the API returns HTTP %s' % (ORG, name, status))

    status, repos = api('/orgs/%s/repos?per_page=100&type=public' % ORG)
    listed = set(ORG_LINK.findall(read('profile/README.md')))
    if status != 200:
        errors.append('cannot list the repositories of %s (HTTP %s)' % (ORG, status))
    else:
        for repo in repos:
            name = repo['name']
            if name == '.github' or repo.get('archived'):
                continue
            if name not in listed:
                errors.append('%s/%s is public and active but missing from profile/README.md' % (ORG, name))

    if errors:
        print('consistency check failed (%d problem(s)):' % len(errors))
        for err in errors:
            print('  - ' + err)
        return 1

    print('consistency check passed: %d org repositories referenced, %d links checked' % (len(referenced), checked_links))
    return 0


if __name__ == '__main__':
    sys.exit(main())
