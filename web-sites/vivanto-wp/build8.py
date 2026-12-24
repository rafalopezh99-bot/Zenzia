# Galería sin fotos repetidas: quita de la galería las fotos que ya salen en otras
# páginas y añade 12 fotos nuevas (n226-n237, carpeta de Drive de Vivanto).
import json, re
SP = '/tmp/claude-0/s/268809450627/scratchpad/vw/'
U = 'https://vivanto.com.uy/wp-content/uploads/2026/12/'
FOTO = r'vivanto-[a-z]+[0-9]+\.jpg'

otras = set()
for f in ('home5.json', 'nos5.json', 'con5.json', 'bod5.json', 'blog5.html'):
    otras |= set(re.findall(FOTO, open(SP + f).read()))

g = json.dumps(json.load(open(SP + 'gal5.json')), ensure_ascii=False)
A = r'<a href=\\"[^"\\]*?(' + FOTO + r')\\" target=\\"_blank\\"><img src=\\"[^"\\]*\\" alt=\\"Boda Vivanto\\"></a>'
quitadas = [m.group(1) for m in re.finditer(A, g) if m.group(1) in otras]
g = re.sub(A, lambda m: '' if m.group(1) in otras else m.group(0), g)

# Repartir las nuevas entre las que quedan (una de cada tres posiciones aprox.)
quedan = [m.group(0) for m in re.finditer(A, g)]
nuevas = [f'<a href=\\"{U}vivanto-n{i}.jpg\\" target=\\"_blank\\"><img src=\\"{U}vivanto-n{i}.jpg\\" alt=\\"Boda Vivanto\\"></a>' for i in range(226, 238) if i != 230 and f'vivanto-n{i}.jpg ' in open('/tmp/claude-0/s/268809450627/scratchpad/upl.txt').read()]  # solo las ya subidas a WP
mix = []
for i, a in enumerate(quedan):
    mix.append(a)
    if nuevas and i % 3 == 0:
        mix.append(nuevas.pop(0))
mix += nuevas
bloque = ''.join(mix)
# Las anclas que quedan están seguidas dentro de .vvm: sustituir el tramo entero
ini = g.index(quedan[0]); fin = g.index(quedan[-1]) + len(quedan[-1])
g = g[:ini].replace('vivanto-f81.jpg', 'vivanto-n230.jpg') + bloque + g[fin:]  # portada: foto nueva
json.dump(json.loads(g), open(SP + 'gal5.json', 'w'))
final = re.findall(A, g) + re.findall(FOTO, g[:ini])
print('quitadas', len(quitadas), 'en galería', len(final), 'repetidas', len(set(final) & otras), 'duplicadas', len(final) - len(set(final)))
