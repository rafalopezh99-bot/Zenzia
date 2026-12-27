# Deja los JSON de la demo estática igual que lo publicado en WordPress (27-12-2026).
import re
SP = '/tmp/claude-0/s/268809450627/scratchpad/vw/'
def sw(t, a, b):
    assert t.count(f'vivanto-{a}.jpg') >= 1, a
    return t.replace(f'vivanto-{a}.jpg', f'vivanto-{b}.jpg')
h = sw(open(SP+'home5.json').read(), 'f105', 'n239'); open(SP+'home5.json','w').write(h)
b = open(SP+'bod5.json').read()
for a, c in (('n244','f121'), ('n243','n201'), ('n242','n238')): b = sw(b, a, c)
open(SP+'bod5.json','w').write(b)
g = open(SP+'gal5.json').read()
for x in ('f89','f121','n201'):
    g, n = re.subn(r'<a href=\\"[^"\\]*vivanto-%s\.jpg\\"[^>]*><img[^>]*></a>' % x, '', g); assert n == 1, x
for a, c in (('f72','n246'), ('n238','n242'), ('n239','f105')): g = sw(g, a, c)
open(SP+'gal5.json','w').write(g)
F = r'vivanto-[a-z]+[0-9]+\.jpg'
gl = re.findall(r'img src=\\"[^"\\]*?(vivanto-[a-z]+[0-9]+\.jpg)', g)
p = set()
for f in ('home5.json','nos5.json','bod5.json','con5.json','blog5.html'): p |= set(re.findall(F, open(SP+f).read()))
print('galería', len(gl), 'dup', len(gl)-len(set(gl)), 'repetidas', sorted(set(gl) & p))
