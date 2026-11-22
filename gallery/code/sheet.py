import sys, math
from PIL import Image
out = sys.argv[1]; names = sys.argv[2:]
ims = [Image.open('../figures/' + n + '.png') for n in names]; w = 1400
th = [(w, int(i.height * w / i.width)) for i in ims]
rows = math.ceil(len(ims) / 2)
hs = [max(th[k][1] for k in range(r*2, min(r*2+2, len(ims)))) for r in range(rows)]
c = Image.new('RGB', (2*w, sum(hs)), 'white'); y = 0
for r in range(rows):
    for j in range(2):
        k = r*2 + j
        if k < len(ims): c.paste(ims[k].resize(th[k]), (j*w, y))
    y += hs[r]
c.save(out)
