#!/usr/bin/env python3
"""Comprueba que ningún enlace o recurso interno de las páginas generadas está roto.

Uso: python3 tools/enlaces.py
Revisa href, src, srcset, url() del CSS, anclas (#id) y las URL de los sitemaps. Sale con código 1 si hay fallos.
"""
import re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://undrlighted.es'


class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs = []; self.ids = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        for k in ('href', 'src', 'content' if a.get('property') in ('og:image', 'og:url') else None):
            if k and a.get(k): self.refs.append(a[k])
        if a.get('srcset'): self.refs += [x.strip().split()[0] for x in a['srcset'].split(',')]


def pagina(ruta):
    f = ROOT / ruta.lstrip('/')
    return f / 'index.html' if ruta.endswith('/') else f


def main():
    paginas = {}
    for f in ROOT.rglob('index.html'):
        if '.git' in f.parts: continue
        ruta = '/' + str(f.parent.relative_to(ROOT)).replace('.', '') + '/'
        ruta = ruta.replace('//', '/')
        p = P(); txt = f.read_text(encoding='utf-8'); p.feed(txt)
        p.refs += re.findall(r'url\((/[^)]+)\)', txt)
        paginas[ruta] = p
    fallos = []; n = 0
    for ruta, p in paginas.items():
        for r in p.refs:
            if r.startswith(BASE): r = r[len(BASE):] or '/'
            s = urlsplit(r)
            if s.scheme in ('mailto', 'http', 'https') or s.netloc: continue
            n += 1
            destino = s.path or ruta
            if destino.endswith('/'):
                if destino not in paginas: fallos.append((ruta, r, 'página no existe')); continue
                if s.fragment and s.fragment not in paginas[destino].ids: fallos.append((ruta, r, 'ancla no existe'))
            elif not (ROOT / unquote(destino).lstrip('/')).is_file():
                fallos.append((ruta, r, 'archivo no existe'))
    for sm in ('sitemap.xml', 'sitemap-imagenes.xml'):
        for loc in re.findall(r'(?:loc>|href=")' + re.escape(BASE) + r'([^<"]*)', (ROOT / sm).read_text(encoding='utf-8')):
            n += 1
            if loc.endswith('/'):
                if loc not in paginas: fallos.append((sm, loc, 'página no existe'))
            elif not (ROOT / loc.lstrip('/')).is_file(): fallos.append((sm, loc, 'archivo no existe'))
    for x in fallos: print('ROTO', *x)
    print(f'{len(paginas)} páginas, {n} referencias internas comprobadas, {len(fallos)} rotas')
    sys.exit(1 if fallos else 0)


if __name__ == '__main__':
    main()
