import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB')
w, h = im.size
px = im.load()
def light(y):
    n = 0; t = 0
    for x in range(0, w, 8):
        t += 1
        r, g, b = px[x, y]
        if (r+g+b)/3 > 190:
            n += 1
    return n / t
top = None
y = h - 1
while y > 0:
    if light(y) > 0.5:
        top = y
    elif top is not None and y < top - 200:
        break
    y -= 1
if top is None:
    print("KEYPAD_NOT_FOUND")
    sys.exit(1)
bottom = h - 120
ah = bottom - top
rows = [top + ah*(i+0.5)/4 for i in range(4)]
cols = [w*(j+0.5)/3 for j in range(3)]
keys = {'1': (0,0), '2': (0,1), '3': (0,2), '4': (1,0), '5': (1,1), '6': (1,2),
        '7': (2,0), '8': (2,1), '9': (2,2), '0': (3,1)}
for d, (ri, ci) in keys.items():
    print("%s %d %d" % (d, int(cols[ci]), int(rows[ri])))
print("KEYPAD_TOP=%d" % top)
