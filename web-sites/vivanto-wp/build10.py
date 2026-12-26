# Inicio, Nosotros y Bodas se quedan como estaban; en la galería las 7 fotos que
# iban a pasar desde esas páginas se cambian por las 7 nuevas (n240-n246).
import json, re
SP = '/tmp/claude-0/s/268809450627/scratchpad/vw/'
CAMBIO = {'f114': 'n241', 'n220': 'n245', 'f72': 'n246', 'f121': 'n244', 'n201': 'n243', 'n214': 'n242', 'f77': 'n240'}
g = open(SP + 'gal5.json').read()
for a, b in CAMBIO.items():
    assert g.count(f'vivanto-{a}.jpg') == 2, a  # href + src
    g = g.replace(f'vivanto-{a}.jpg', f'vivanto-{b}.jpg')
open(SP + 'gal5.json', 'w').write(g)
FOTO = r'vivanto-[a-z]+[0-9]+\.jpg'
otras = set()
for f in ('home5.json', 'nos5.json', 'con5.json', 'bod5.json', 'blog5.html'): otras |= set(re.findall(FOTO, open(SP + f).read()))
gl = [x.split('\\')[0] for x in re.findall(r'vivanto-[a-z]+\d+\.jpg\\" target', g)]
todo = g + ' '.join(open(SP + f).read() for f in ('home5.json', 'nos5.json', 'con5.json', 'bod5.json', 'blog5.html'))
print('galería', len(gl), 'repetidas con páginas', sorted(set(gl) & otras), 'duplicadas', len(gl) - len(set(gl)), 'quitadas presentes', [n for n in ('n212', 'n213', 'n218') if n in todo])
for k, t in (('home', open(SP+'home5.json').read()), ('nos', open(SP+'nos5.json').read()), ('bod', open(SP+'bod5.json').read())):
    l = re.findall(FOTO, t); print(k, 'repetidas dentro', len(l) - len(set(l)))
