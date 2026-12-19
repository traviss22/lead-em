#!/usr/bin/env python3
"""Build Lead 'Em into two self-contained pages in docs/ (ready for GitHub Pages or any web host).

    python3 build.py

src/game.html -> docs/index.html   (the game, for the computer/TV)
src/gun.html  -> docs/gun.html     (the phone controller)
Each output file has its libraries inlined, so it works with no other files next to it.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = os.path.join(HERE, 'src'), os.path.join(HERE, 'docs')

def inline(html, name):
    tag = f'<script src="lib/{name}"></script>'
    assert html.count(tag) == 1, f'{tag} not found exactly once'
    js = open(os.path.join(SRC, 'lib', name), encoding='utf-8').read().replace('</script>', '<\\/script>')
    return html.replace(tag, '<script>' + js + '</script>')

def build(src, dst, libs, strip_debug=False):
    html = open(os.path.join(SRC, src), encoding='utf-8').read()
    for lib in libs:
        html = inline(html, lib)
    if strip_debug:
        html = re.sub(r"window\.FW=\{[^}]*\};", "", html)   # test hook, not needed in the shipped game
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, dst), 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'{dst}: {len(html)//1024} KB')

build('game.html', 'index.html', ['three.min.js', 'qrcode.js', 'peerjs.min.js'], strip_debug=True)
build('gun.html', 'gun.html', ['peerjs.min.js'])
open(os.path.join(OUT, '.nojekyll'), 'w').close()
