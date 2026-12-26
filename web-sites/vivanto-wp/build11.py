# Nosotros y Bodas estrenan 5 de las fotos nuevas; las que salen de esas páginas
# ocupan su sitio en la galería. Inicio no se toca.
import json, re
SP = '/tmp/claude-0/s/268809450627/scratchpad/vw/'
PAG = {'nos5': {'f72': 'n246'}, 'bod5': {'f121': 'n244', 'n201': 'n243', 'n214': 'n242', 'f77': 'n240'}}
g = open(SP + 'gal5.json').read()
for k, m in PAG.items():
    t = open(SP + k + '.json').read()
    for a, b in m.items():
        assert t.count(f'vivanto-{a}.jpg') == 1 and g.count(f'vivanto-{b}.jpg') == 2, (k, a, b)
        t = t.replace(f'vivanto-{a}.jpg', f'vivanto-{b}.jpg')
        g = g.replace(f'vivanto-{b}.jpg', f'vivanto-{a}.jpg')
    open(SP + k + '.json', 'w').write(t)
open(SP + 'gal5.json', 'w').write(g)
FOTO = r'vivanto-[a-z]+[0-9]+\.jpg'
otras = set()
for f in ('home5.json', 'nos5.json', 'con5.json', 'bod5.json', 'blog5.html'): otras |= set(re.findall(FOTO, open(SP + f).read()))
gl = [x.split('\\')[0] for x in re.findall(r'vivanto-[a-z]+\d+\.jpg\\" target', g)]
print('galería', len(gl), 'repetidas', sorted(set(gl) & otras), 'duplicadas', len(gl) - len(set(gl)))
for k in ('home5', 'nos5', 'bod5'):
    l = re.findall(FOTO, open(SP + k + '.json').read()); print(k, 'repetidas dentro', len(l) - len(set(l)))
