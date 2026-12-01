"""Set stable GitHub download/update URLs; run from any working directory."""
import argparse,re
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('repository',help='OWNER/REPOSITORY');p.add_argument('--branch',default='main');a=p.parse_args()
if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',a.repository):p.error('Use OWNER/REPOSITORY')
if not re.fullmatch(r'[A-Za-z0-9_.-]+',a.branch):p.error('Use a simple branch name')
root=Path(__file__).resolve().parents[1];s=(root/'src/TES.source.js').read_text();end=s.index('// ==/UserScript==');head=s[:end]
head=re.sub(r'^// @(?:updateURL|downloadURL|supportURL|homepageURL)\s+.*\n','',head,flags=re.M)
base=f'https://raw.githubusercontent.com/{a.repository}/{a.branch}'
head+=f'// @updateURL    {base}/TES.meta.js\n// @downloadURL  {base}/TES.user.js\n// @supportURL   https://github.com/{a.repository}/issues\n// @homepageURL  https://github.com/{a.repository}\n'
(root/'TES.user.js').write_text(head+s[end:]);(root/'TES.meta.js').write_text(head+'// ==/UserScript==\n')
print('Configured release for',a.repository)
