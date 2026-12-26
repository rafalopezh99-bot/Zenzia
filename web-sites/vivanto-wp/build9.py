# Quita n212, n213, n218 de la web; mete 10 fotos nuevas (n238-n247):
# 7 sustituyen fotos de las páginas (que pasan a la galería) y 3 ocupan el hueco de las quitadas.
import json, re
SP = '/tmp/claude-0/s/268809450627/scratchpad/vw/'
U = 'https://vivanto.com.uy/wp-content/uploads/2026/12/'
CAMBIO = {'home5': {'f114': 'n241', 'n220': 'n245'}, 'nos5': {'f72': 'n246'},
          'bod5': {'f121': 'n244', 'n201': 'n243', 'n214': 'n242', 'f77': 'n240'}}
for k, m in CAMBIO.items():
    t = open(SP + k + '.json').read()
    for a, b in m.items():
        assert t.count(f'vivanto-{a}.jpg') == 1, (k, a); t = t.replace(f'vivanto-{a}.jpg', f'vivanto-{b}.jpg')
    open(SP + k + '.json', 'w').write(t)
A = lambda n: f'<a href=\\"{U}vivanto-{n}.jpg\\" target=\\"_blank\\"><img src=\\"{U}vivanto-{n}.jpg\\" alt=\\"Boda Vivanto\\"></a>'
g = json.dumps(json.load(open(SP + 'gal5.json')), ensure_ascii=False)
for a, b in (('n212', 'n238'), ('n213', 'n239'), ('n218', 'n247')):
    assert g.count(A(a)) == 1, a; g = g.replace(A(a), A(b))
pasan = [v for m in CAMBIO.values() for v in m]
ancl = re.findall(r'<a href=\\"[^"\\]*\\" target=\\"_blank\\"><img src=\\"[^"\\]*\\" alt=\\"Boda Vivanto\\"></a>', g)
for i, n in enumerate(pasan):  # repartidas por la galería
    ref = ancl[min(len(ancl) - 1, 3 + i * 5)]; g = g.replace(ref, ref + A(n), 1)
json.dump(json.loads(g), open(SP + 'gal5.json', 'w'))
FOTO = r'vivanto-[a-z]+[0-9]+\.jpg'
otras = set()
for f in ('home5.json', 'nos5.json', 'con5.json', 'bod5.json', 'blog5.html'): otras |= set(re.findall(FOTO, open(SP + f).read()))
gl = re.findall(r'vivanto-[a-z]+\d+\.jpg\\" target', g); gl = [x.split('\\')[0] for x in gl]
todas = ' '.join(open(SP + f).read() for f in ('home5.json', 'nos5.json', 'con5.json', 'bod5.json', 'blog5.html')) + g
print('galería', len(gl), 'repetidas', len(set(gl) & otras), 'duplicadas', len(gl) - len(set(gl)),
      'quitadas siguen', [n for n in ('n212', 'n213', 'n218') if n in todas])
