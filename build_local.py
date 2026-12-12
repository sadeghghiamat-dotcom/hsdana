#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build a fully standalone, single-file local copy of the hsdana admin panel.
Embeds every JSON data file directly inside the HTML (as <script type="application/json">
blocks) so the page needs ZERO network/fetch calls and ZERO local web server.
Just double-click the produced file and open it in a browser.

The original index.html (used for the real hosted site at hsdana.ir) is left
completely untouched — this only reads it and writes a new file.
"""
import os, sys

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_HTML = os.path.join(SRC_DIR, 'index.html')
OUT_HTML = os.path.join(SRC_DIR, 'hsdana-local.html')

# every JSON file the page's jf() function fetches by name
FILES = [
    'contacts.json', 'jam_catalog.json', 'jam_sales_summary.json',
    'jam_cash.json', 'jam_cheques.json', 'sanaye_ledger.json',
    'jam_inv_new.json', 'jam_inv_old_1.json', 'jam_inv_old_2.json',
    'jam_inv_old_3.json', 'jam_inv_old_4.json', 'jam_inv_old_5.json',
    'products.json', 'specs.json', 'parts.json',
]

def main():
    with open(SRC_HTML, encoding='utf-8') as f:
        html = f.read()

    blocks = []
    total = 0
    for name in FILES:
        path = os.path.join(SRC_DIR, name)
        if not os.path.isfile(path):
            print('skip (not found):', name)
            continue
        with open(path, encoding='utf-8') as f:
            raw = f.read()
        total += len(raw)
        # a literal "</script" inside the JSON text would end the tag early — split it
        safe = raw.replace('</script', '<\\/script')
        blocks.append(
            '<script type="application/json" id="data-%s">%s</script>' % (name, safe)
        )
        print('embedded:', name, '(%.1f MB)' % (len(raw) / 1024 / 1024))

    inject = '\n'.join(blocks)
    if '</body>' in html:
        html = html.replace('</body>', inject + '\n</body>', 1)
    else:
        html += inject

    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)

    size_mb = os.path.getsize(OUT_HTML) / 1024 / 1024
    print('\nWrote', OUT_HTML, '(%.1f MB total)' % size_mb)
    print('Open this single file directly in a browser — no server needed.')

if __name__ == '__main__':
    main()
