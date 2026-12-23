# A cat secretly running a Christmas bakery after hours: caught mid-shift,
# chef hat on, oven glowing, flour everywhere, nobody supposed to know.
INK = (58, 40, 44)

def star(cx, cy, r, c, rot=-90):
    pts = []
    for i in range(10):
        a = math.radians(rot + i * 36)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    poly(pts, c)

def bulb(x, y, c):
    circle(x, y, 21, c + (70,))          # halo
    circle(x, y, 11, c)
    circle(x - 4, y - 4, 4, (255, 255, 255))
    rect(x - 4, y - 17, x + 4, y - 9, (70, 60, 60))

def swag(x0, x1, y, sag, cols):
    pts = []
    for i in range(41):
        t = i / 40
        pts.append((x0 + (x1 - x0) * t, y + sag * 4 * t * (1 - t)))
    path(pts, 5, (46, 84, 62))
    for i in range(1, 10):
        t = i / 10
        x = x0 + (x1 - x0) * t
        yy = y + sag * 4 * t * (1 - t)
        bulb(x, yy + 16, cols[i % len(cols)])

def pawprint(x, y, a, c, s=1.0):
    rellipse(x, y, 17 * s, 13 * s, a, c)
    for dx, dy in ((-20, -13), (-7, -20), (7, -20), (20, -13)):
        circle(x + dx * s, y + dy * s, 7 * s, c)

def gingerbread(x, y, s, c=(176, 106, 58)):
    # little gingerbread figure: head, body, arms, icing dots
    circle(x, y - 34 * s, 17 * s, c)
    rrect(x - 15 * s, y - 20 * s, x + 15 * s, y + 34 * s, 13 * s, c)
    line(x - 30 * s, y - 6 * s, x + 30 * s, y - 6 * s, 15 * s, c)
    line(x - 10 * s, y + 28 * s, x - 16 * s, y + 52 * s, 14 * s, c)
    line(x + 10 * s, y + 28 * s, x + 16 * s, y + 52 * s, 14 * s, c)
    circle(x - 6 * s, y - 38 * s, 3 * s, (255, 250, 240))
    circle(x + 6 * s, y - 38 * s, 3 * s, (255, 250, 240))
    arc(x, y - 32 * s, 7 * s, 6 * s, 20, 160, 3 * s, (255, 250, 240))
    for dy in (-6, 8, 22):
        circle(x, y + dy * s, 4 * s, (216, 72, 72))

def draw():
    # ---- night wall, warm from below ----
    vgrad(0, 1024, (38, 52, 78), (96, 58, 62))
    rect(0, 640, 1024, 1024, (84, 52, 58))
    for x in range(0, 1025, 128):                     # wall panels
        line(x, 0, x, 660, 4, (255, 220, 180, 26))

    # ---- arched window, snowy night (left): the outside world asleep ----
    rrect_o(56, 96, 322, 500, 90, (24, 38, 72), (122, 82, 56), 14)
    circle(258, 172, 34, (250, 240, 205))             # moon
    circle(242, 160, 30, (24, 38, 72))
    for x, y, r in ((105,150,5),(160,120,4),(205,205,4),(120,250,4),(285,275,5),
                    (95,330,5),(170,300,4),(250,355,4),(140,410,5),(275,440,4),
                    (105,455,4),(205,455,5),(300,150,4),(80,205,4)):
        circle(x, y, r, (240, 246, 255))
    poly([(56,430),(150,385),(240,425),(322,395),(322,500),(56,500)], (226, 238, 250))
    poly([(56,465),(170,430),(322,462),(322,500),(56,500)], (245, 250, 255))
    # tiny distant houses with lit windows, everyone home asleep
    for hx, hy, hc in ((105, 408, (52, 66, 96)), (225, 398, (62, 56, 92))):
        rect(hx - 26, hy, hx + 26, hy + 38, hc)
        poly([(hx - 32, hy), (hx, hy - 26), (hx + 32, hy)], (240, 246, 255))
        rect(hx - 8, hy + 12, hx + 8, hy + 28, (255, 196, 92))
    line(189, 100, 189, 496, 12, (122, 82, 56))
    line(60, 300, 318, 300, 12, (122, 82, 56))
    # half-drawn blind: somebody does not want to be seen
    rect(56, 96, 322, 168, (196, 84, 78))
    for yy in (116, 136, 156):
        line(56, yy, 322, yy, 5, (168, 62, 58))
    rect(56, 160, 322, 172, (150, 52, 50))
    line(300, 172, 300, 232, 4, (240, 225, 200)); circle(300, 240, 8, (240, 225, 200))
    # wreath on the window
    circle(189, 300, 58, (52, 116, 70)); circle(189, 300, 34, (24, 38, 72))
    line(189, 300, 189, 300, 1, (24, 38, 72))
    for i in range(12):
        a = math.radians(i * 30 + 12)
        circle(189 + 47 * math.cos(a), 300 + 47 * math.sin(a), 8,
               (216, 72, 72) if i % 2 else (255, 196, 92))
    poly([(176,352),(189,338),(202,352),(196,378),(189,368),(182,378)], (216, 72, 72))

    # ---- shelf with jars and loaves (top centre-right) ----
    rect(596, 196, 986, 214, (122, 82, 56))
    rect(596, 210, 986, 218, (96, 62, 42))
    for jx, jc, lid in ((640,(240,150,160),(216,72,72)), (712,(150,205,170),(52,116,70)),
                        (784,(255,205,120),(216,140,60))):
        rrect_o(jx - 30, 128, jx + 30, 198, 12, jc + (215,), INK, 5)
        rect(jx - 34, 112, jx + 34, 130, lid)
        for dx, dy in ((-14,150),(10,142),(-4,172),(16,180),(-18,184)):
            circle(jx + dx, dy, 9, (255, 250, 240, 190))
    for lx in (872, 940):                              # loaves
        ell_o(lx, 172, 46, 30, (222, 158, 92), INK, 5)
        for dx in (-22, 0, 22):
            line(lx + dx - 8, 156, lx + dx + 8, 168, 6, (186, 116, 62))
    # hanging utensils under shelf
    for ux in (640, 700, 760):
        line(ux, 218, ux, 258, 5, (200, 205, 215))
    circle(640, 272, 15, (200, 205, 215)); circle(640, 272, 9, (96, 58, 62))
    rrect(688, 256, 712, 292, 8, (200, 205, 215))
    poly([(748,256),(772,256),(766,296),(754,296)], (200, 205, 215))

    # ---- glowing oven (right): tonight's secret batch inside ----
    rrect_o(716, 356, 982, 706, 26, (140, 74, 64), INK, 7)
    rrect(716, 356, 982, 410, 26, (166, 92, 76))
    rect(716, 392, 982, 410, (166, 92, 76))
    for kx in (768, 849, 930):                         # knobs
        circle(kx, 383, 17, (250, 240, 220)); circle(kx, 383, 7, (216, 72, 72))
    rrect_o(746, 438, 952, 640, 34, (255, 166, 66), INK, 8)
    rrect(758, 450, 940, 628, 28, (255, 196, 92))
    ellipse(849, 640, 120, 60, (255, 226, 150, 160))   # fire glow
    rect(766, 540, 932, 552, (150, 84, 52))             # tray
    for gx in (828, 874, 920):
        gingerbread(gx, 492, 0.62)
    for fx, fh in ((786, 44), (849, 60), (912, 44)):   # flames
        poly([(fx - 20, 628), (fx, 628 - fh), (fx + 20, 628)], (255, 130, 50))
        poly([(fx - 10, 628), (fx, 628 - fh * 0.6), (fx + 10, 628)], (255, 214, 110))
    line(746, 424, 952, 424, 14, (200, 205, 215))      # handle
    # striped towel on the handle
    poly_o([(752,424),(800,424),(796,512),(756,512)], (250, 246, 238), INK, 5)
    for yy in (452, 476, 500):
        line(755, yy, 798, yy, 9, (216, 72, 72))
    ellipse(849, 716, 170, 26, (255, 180, 90, 90))     # warm spill on floor

    # ---- string lights + garland across the top ----
    swag(-10, 350, 26, 74, [(255,196,92),(216,72,72),(120,205,150),(255,170,200)])
    swag(340, 700, 14, 82, [(216,72,72),(255,196,92),(150,190,255),(120,205,150)])
    swag(690, 1034, 26, 74, [(120,205,150),(255,170,200),(255,196,92),(216,72,72)])
    for gx in range(30, 1024, 62):                     # pine garland dots
        circle(gx, 12 + 8 * math.sin(gx / 90), 17, (46, 102, 66))
    for gx in range(60, 1024, 124):
        circle(gx, 16 + 8 * math.sin(gx / 90), 7, (216, 72, 72))

    # ---- THE CAT: big, centre, caught in the act ----
    FUR, FURD, CREAM = (240, 158, 84), (214, 120, 58), (255, 240, 222)
    # tail curling out from behind the counter, striped, tip up
    bez((330,760),(205,730),(185,585),(262,520), 52, FUR)
    bez((330,760),(205,730),(185,585),(262,520), 52, FUR)
    for tx, ty in ((212,648),(222,586),(252,540)):
        rellipse(tx, ty, 27, 13, -38, FURD)
    circle(266, 514, 27, CREAM)
    # body behind counter
    ell_o(512, 640, 196, 210, FUR, INK, 8)
    # apron: cream bib, red straps, heart pocket
    poly([(430,560),(594,560),(640,800),(384,800)], CREAM)
    poly([(430,560),(594,560),(606,640),(418,640)], (255, 248, 234))
    line(448, 566, 492, 486, 20, (216, 72, 72))
    line(576, 566, 532, 486, 20, (216, 72, 72))
    line(396, 656, 628, 656, 16, (216, 72, 72))
    rrect_o(474, 672, 550, 738, 14, (255, 248, 234), (216, 72, 72), 5)
    heart(512, 702, 24, (216, 72, 72))
    # ears
    poly_o([(356,344),(352,176),(478,268)], FUR, INK, 8)
    poly_o([(668,344),(672,176),(546,268)], FUR, INK, 8)
    poly([(380,306),(384,220),(448,274)], (248, 170, 180))
    poly([(644,306),(640,220),(576,274)], (248, 170, 180))
    # head
    ell_o(512, 404, 186, 168, FUR, INK, 8)
    for dx in (-52, 0, 52):                            # forehead stripes
        line(512 + dx, 252, 512 + dx, 292, 13, FURD)
    for s in (-1, 1):                                  # cheek stripes
        line(512 + s * 150, 420, 512 + s * 182, 408, 11, FURD)
        line(512 + s * 146, 462, 512 + s * 176, 462, 11, FURD)
    ellipse(512, 486, 112, 80, CREAM)                  # muzzle
    # wide guilty eyes, glancing left at the window/door
    for cx in (440, 584):
        ell_o(cx, 404, 44, 52, (255, 255, 255), INK, 6)
        circle(cx - 17, 398, 27, (70, 160, 96))
        circle(cx - 17, 398, 14, (30, 28, 34))
        circle(cx - 26, 386, 9, (255, 255, 255))
        arc(cx, 372, 50, 46, 195, 345, 11, INK)        # raised brows
    poly([(494,466),(530,466),(512,490)], (232, 110, 130))   # nose
    ellipse(512, 452, 15, 9, (255, 252, 245, 220))     # flour on the nose!
    arc(512, 500, 26, 20, 25, 155, 7, INK)             # small oops mouth
    circle(512, 516, 11, (150, 70, 80))
    ellipse(386, 486, 34, 19, (246, 160, 170, 160))
    ellipse(638, 486, 34, 19, (246, 160, 170, 160))
    ellipse(622, 448, 20, 13, (255, 252, 245, 200))    # flour smudge on cheek
    for s in (-1, 1):                                  # whiskers
        for dy, tilt in ((-16,-20),(2,0),(20,20)):
            line(512 + s * 74, 480 + dy, 512 + s * 196, 480 + dy + tilt, 5, (255,255,255))
    # chef hat, tilted, slightly too small for the head
    rellipse(512, 238, 128, 34, -6, (255, 252, 246))
    for hx, hy, hr in ((428,196,58),(512,168,72),(596,196,58)):
        ell_o(hx, hy, hr, hr * 0.82, (255, 252, 246), INK, 6)
    rellipse(512, 242, 132, 30, -6, (255, 252, 246))
    line(392, 252, 632, 226, 8, (226, 214, 198))
    star(596, 168, 17, (255, 196, 92))                 # a stray sprinkle star on the hat

    # ---- counter ----
    poly([(0,742),(1024,742),(1024,800),(0,800)], (250, 238, 218))   # floury top
    rect(0, 742, 1024, 756, (255, 248, 234))
    rect(0, 800, 1024, 1024, (122, 78, 56))            # wooden front
    for px in range(64, 1024, 128):
        rrect_o(px - 48, 838, px + 48, 972, 16, (140, 92, 64), (96, 58, 42), 5)
    rect(0, 800, 1024, 816, (96, 58, 42))
    # garland + bows along the counter front
    swag(-6, 346, 812, 52, [(255,196,92),(216,72,72),(120,205,150)])
    swag(340, 690, 812, 52, [(216,72,72),(255,196,92),(150,190,255)])
    swag(684, 1030, 812, 52, [(120,205,150),(255,170,200),(255,196,92)])
    # flour dust + paw prints across the counter top: evidence everywhere
    for fx, fy, fr in ((180,772,90),(470,782,120),(760,774,100),(930,784,70)):
        ellipse(fx, fy, fr, 17, (255, 252, 246, 200))
    pawprint(268, 778, -14, (226, 208, 186))
    pawprint(392, 790, 10, (226, 208, 186), 0.9)
    pawprint(668, 784, -8, (226, 208, 186))
    pawprint(806, 792, 14, (226, 208, 186), 0.85)

    # ---- arms over the counter (drawn after it, paws at work) ----
    bez((392,640),(330,700),(348,742),(404,756), 62, FUR)   # left arm to rolling pin
    bez((640,630),(712,672),(724,712),(700,742), 62, FUR)   # right arm, tray paw
    # rolling pin + dough, front-left of cat
    ellipse(452, 782, 104, 26, (252, 232, 198))
    ellipse(452, 776, 104, 24, (255, 242, 214))
    rellipse(452, 756, 118, 21, -4, (222, 170, 112))
    rellipse(452, 750, 118, 19, -4, (238, 192, 138))
    line(322, 766, 362, 762, 20, (186, 128, 80))
    line(544, 744, 584, 740, 20, (186, 128, 80))
    ell_o(404, 742, 42, 30, FUR, INK, 6)                # paw gripping the pin
    for dx in (-26, 0, 26):
        line(404 + dx, 722, 404 + dx, 742, 6, FURD)
    # right paw holding a tray of fresh star cookies, frozen mid-serve
    ellipse(712, 728, 96, 23, (176, 186, 200))
    ellipse(712, 722, 96, 21, (205, 214, 226))
    for sx, sy in ((656,708),(712,696),(768,708)):
        star(sx, sy, 30, (232, 172, 96))
        star(sx, sy, 16, (255, 250, 240))
    ell_o(648, 750, 40, 29, FUR, INK, 6)
    for dx in (-24, 0, 24):
        line(648 + dx, 733, 648 + dx, 750, 6, FURD)
    for sx in (688, 744):                              # cookie steam
        bez((sx,668),(sx-13,646),(sx+13,628),(sx,608), 6, (255,255,255,95))

    # ---- tiered Christmas cake (left, on a stand) ----
    ellipse(168, 742, 86, 16, (205, 214, 226))
    rect(158, 742, 178, 772, (176, 186, 200)); ellipse(168, 776, 52, 12, (176, 186, 200))
    for cy, cw, ch, cc in ((690,150,64,(255,248,238)), (632,118,58,(248,205,215)),
                           (580,86,52,(255,248,238))):
        rrect_o(168 - cw // 2, cy - ch, 168 + cw // 2, cy, 14, cc, INK, 5)
        for dx in range(-cw // 2 + 18, cw // 2 - 8, 30):   # icing drips
            circle(168 + dx, cy - ch + 8, 11, (255, 255, 255))
        for dx in range(-cw // 2 + 24, cw // 2 - 12, 42):  # berries
            circle(168 + dx, cy - 20, 9, (216, 72, 72))
            circle(168 + dx + 14, cy - 20, 7, (70, 150, 90))
    star(168, 512, 30, (255, 196, 92))
    line(168, 528, 168, 546, 6, (216, 150, 60))
    # candy jar + candy canes beside the cake
    rrect_o(268, 648, 330, 744, 14, (190, 226, 240, 200), INK, 5)
    rect(262, 630, 336, 650, (216, 72, 72))
    for cx2, cy2, cc in ((288,690,(216,72,72)),(312,706,(120,205,150)),(290,722,(255,196,92))):
        circle(cx2, cy2, 15, cc); circle(cx2, cy2, 7, (255,255,255))

    # ---- gingerbread house + mug (right of counter) ----
    poly_o([(852,744),(852,664),(916,614),(980,664),(980,744)], (176, 106, 58), INK, 6)
    poly_o([(838,668),(916,602),(994,668),(968,668),(916,624),(864,668)], (255,250,245), INK, 5)
    rrect_o(894, 686, 938, 744, 16, (120, 66, 40), INK, 5)
    circle(916, 664, 15, (255, 214, 120))
    for dx, dy in ((872,690),(960,690),(872,722),(960,722)):
        circle(dx, dy, 9, (216, 72, 72))

    # ---- blank menu board on the wall (no lettering, just doodles) ----
    line(472, 820, 472, 856, 5, (240, 225, 200)); line(552, 820, 552, 856, 5, (240, 225, 200))
    rrect_o(448, 856, 576, 962, 14, (64, 78, 72), (122, 82, 56), 8)
    star(486, 896, 21, (255, 240, 210))
    circle(538, 896, 18, (255, 240, 210)); circle(538, 896, 10, (216, 72, 72))
    for yy, ww in ((930, 88), (948, 62)):
        line(468, yy, 468 + ww, yy, 8, (255, 240, 210, 200))

    # sparkles: a little midnight magic, kept sparse
    for sx, sy, sr in ((330,300,15),(700,300,13),(90,580,13),(960,300,15),(512,84,13)):
        star(sx, sy, sr, (255, 226, 150, 210))

import math, os, struct, zlib

W = 1024
SS = 2
S = W * SS
buf = bytearray(S * S * 3)

def _span(y, x0, x1, c):
    if y < 0 or y >= S: return
    x0 = max(0, int(x0)); x1 = min(S - 1, int(x1))
    if x1 < x0: return
    i = (y * S + x0) * 3
    n = x1 - x0 + 1
    if len(c) == 3:
        buf[i:i + n * 3] = bytes(c) * n
    else:
        a = c[3] / 255.0; ia = 1 - a
        for k in range(n):
            j = i + k * 3
            buf[j] = int(c[0] * a + buf[j] * ia)
            buf[j+1] = int(c[1] * a + buf[j+1] * ia)
            buf[j+2] = int(c[2] * a + buf[j+2] * ia)

def rect(x0, y0, x1, y1, c):
    for y in range(int(y0*SS), int(y1*SS)+1):
        _span(y, x0*SS, x1*SS, c)

def vgrad(y0, y1, c0, c1):
    for yy in range(int(y0), int(y1)+1):
        t = (yy - y0) / max(1, (y1 - y0))
        c = tuple(int(c0[i] + (c1[i]-c0[i]) * t) for i in range(3))
        rect(0, yy, W, yy+1, c)

def ellipse(cx, cy, rx, ry, c):
    y0, y1 = int((cy-ry)*SS), int((cy+ry)*SS)
    for y in range(y0, y1+1):
        dy = (y/SS - cy) / ry
        if abs(dy) >= 1: continue
        dx = rx * math.sqrt(1 - dy*dy)
        _span(y, (cx-dx)*SS, (cx+dx)*SS, c)

def circle(cx, cy, r, c): ellipse(cx, cy, r, r, c)

def poly(pts, c):
    p = [(x*SS, y*SS) for x, y in pts]
    ys = [q[1] for q in p]
    for y in range(int(min(ys)), int(max(ys))+1):
        xs = []
        for i in range(len(p)):
            x1, y1 = p[i]; x2, y2 = p[(i+1) % len(p)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs)-1, 2):
            _span(y, xs[i], xs[i+1], c)

def rellipse(cx, cy, rx, ry, deg, c, n=56):
    a = math.radians(deg); ca, sa = math.cos(a), math.sin(a)
    pts = []
    for i in range(n):
        t = 2*math.pi*i/n
        ex, ey = rx*math.cos(t), ry*math.sin(t)
        pts.append((cx + ex*ca - ey*sa, cy + ex*sa + ey*ca))
    poly(pts, c)

def rrect(x0, y0, x1, y1, r, c):
    rect(x0+r, y0, x1-r, y1, c); rect(x0, y0+r, x1, y1-r, c)
    for cx, cy in ((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)):
        circle(cx, cy, r, c)

def line(x1, y1, x2, y2, w, c):
    dx, dy = x2-x1, y2-y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy/L*w/2, dx/L*w/2
    poly([(x1+nx,y1+ny),(x2+nx,y2+ny),(x2-nx,y2-ny),(x1-nx,y1-ny)], c)
    circle(x1, y1, w/2, c); circle(x2, y2, w/2, c)

def path(pts, w, c):
    for i in range(len(pts)-1):
        line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], w, c)

def bez(p0, p1, p2, p3, w, c, n=28):
    pts = []
    for i in range(n+1):
        t = i/n; u = 1-t
        pts.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],
                    u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
    path(pts, w, c)

def arc(cx, cy, rx, ry, a0, a1, w, c, n=32):
    pts = [(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/n)),
            cy+ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    path(pts, w, c)

def ell_o(cx, cy, rx, ry, c, oc, o=7):
    ellipse(cx, cy, rx+o, ry+o, oc); ellipse(cx, cy, rx, ry, c)

def poly_o(pts, c, oc, o=7):
    cx = sum(p[0] for p in pts)/len(pts); cy = sum(p[1] for p in pts)/len(pts)
    big = []
    for x, y in pts:
        dx, dy = x-cx, y-cy; L = math.hypot(dx, dy) or 1
        big.append((x+dx/L*o, y+dy/L*o))
    poly(big, oc); poly(pts, c)

def rrect_o(x0, y0, x1, y1, r, c, oc, o=7):
    rrect(x0-o, y0-o, x1+o, y1+o, r+o, oc); rrect(x0, y0, x1, y1, r, c)

def heart(cx, cy, s, c):
    pts = []
    for i in range(48):
        t = 2*math.pi*i/48
        x = 16*math.sin(t)**3
        y = 13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
        pts.append((cx + x*s/16, cy - y*s/16))
    poly(pts, c)

def shadow(cx, cy, rx, ry):
    ellipse(cx, cy, rx, ry, (60, 40, 30, 70))

def save(path):
    raw = bytearray()
    for y in range(W):
        raw.append(0)
        r0 = (2*y)*S*3; r1 = (2*y+1)*S*3
        for x in range(W):
            i0 = r0 + 6*x; i1 = r1 + 6*x
            raw.append((buf[i0]+buf[i0+3]+buf[i1]+buf[i1+3])//4)
            raw.append((buf[i0+1]+buf[i0+4]+buf[i1+1]+buf[i1+4])//4)
            raw.append((buf[i0+2]+buf[i0+5]+buf[i1+2]+buf[i1+5])//4)
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, W, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f: f.write(png)

def main():
    draw()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    save(os.path.join(out, "entry.png"))

if __name__ == "__main__":
    main()
