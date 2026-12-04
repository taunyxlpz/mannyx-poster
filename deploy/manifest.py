#!/usr/bin/env python3
"""Build manifest.json for a release folder: every file with its expected Content-Type.
Stops if a file has an extension we do not know, so nothing is ever uploaded without a type."""
import json, os, sys
TYPES = {'html': 'text/html', 'xml': 'application/xml', 'txt': 'text/plain', 'webp': 'image/webp',
         'avif': 'image/avif', 'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg',
         'pdf': 'application/pdf', 'woff2': 'font/woff2', 'svg': 'image/svg+xml', 'ico': 'image/x-icon',
         'css': 'text/css', 'js': 'text/javascript', 'json': 'application/json'}
SPECIAL = {'_headers': 'text/plain', '_redirects': 'text/plain'}
d = sys.argv[1]; files = []; bad = []
for n in sorted(os.listdir(d)):
    if n in ('manifest.json', '_files.txt') or os.path.isdir(os.path.join(d, n)):
        if os.path.isdir(os.path.join(d, n)): bad.append(n + ' (folder: upload is flat)')
        continue
    ext = n.rsplit('.', 1)[-1].lower() if '.' in n else ''
    t = SPECIAL.get(n) or TYPES.get(ext)
    if not t: bad.append(n); continue
    path = None if n in SPECIAL else ('/' if n == 'index.html' else '/' + (n[:-5] if n.endswith('.html') else n))
    files.append({'name': n, 'type': t, 'path': path, 'bytes': os.path.getsize(os.path.join(d, n))})
if bad: sys.exit('STOP — unknown type or folder: ' + ', '.join(bad))
json.dump({'files': files}, open(os.path.join(d, 'manifest.json'), 'w'), indent=1)
print(f'manifest.json: {len(files)} files, all typed')
