"""Renders the original block-world backgrounds in frontend/bg. Needs numpy and Pillow.
Usage: python tools/make_backgrounds.py [scene ...]"""
import sys, json, pathlib, numpy as np
from PIL import Image
OUT = pathlib.Path(__file__).parents[1] / "frontend" / "bg"
NX, NY, NZ = 41, 22, 56
rng = np.random.default_rng(7)
TEX, EMIT, REFL = [np.zeros((16,16,3))], [0.], [0.]
ID = {}

def block(name, rgb, style="noise", accent=None, emit=0., refl=0.):
    c = np.array(rgb, float); a = np.array(accent if accent else [v*.6 for v in rgb], float)
    t = c * (rng.uniform(.84, 1.14, (8,8,1)).repeat(2,0).repeat(2,1)) * rng.uniform(.94,1.06,(16,16,1))
    y, x = np.mgrid[0:16, 0:16]
    m = None
    if style == "brick": m = (y%4==3) | (((x + (y//4%2)*4) % 8)==7)
    if style == "plank": m = (y%4==3) | ((x==(y//4*5+3)%16))
    if style == "log": m = (x%4==0) & (rng.random((16,16))<.85)
    if style == "tile": m = (x%8==0) | (y%8==0)
    if style == "frame": m = (x<2)|(x>13)|(y<2)|(y>13)
    if style == "speck": m = rng.random((8,8)).repeat(2,0).repeat(2,1) > .68
    if style == "books":
        cols = np.array([(150,50,45),(50,95,140),(70,125,65),(190,150,60),(110,70,130)])
        t = cols[rng.integers(0,5,16)][None,:,:].repeat(16,0) * rng.uniform(.85,1.1,(16,16,1)); m = (y%8<2) | (x%3==0); a = np.array((95,66,38))
    if style == "map":
        land = rng.random((4,4)).repeat(4,0).repeat(4,1) > .35
        t = np.where(land[...,None], c, a) * rng.uniform(.9,1.1,(16,16,1)); m = None
    if m is not None: t = np.where(m[...,None], a * rng.uniform(.9,1.1,(16,16,1)), t)
    ID[name] = len(TEX); TEX.append(np.clip(t,0,255)); EMIT.append(emit); REFL.append(refl)

block("stone",(125,128,132)); block("cobble",(112,114,118),"speck"); block("deep",(72,76,82),"brick")
block("slate",(62,66,72),"tile",refl=.32); block("pillar",(130,134,128),"log"); block("teal",(30,128,122),"speck")
block("dteal",(32,92,92),"plank"); block("wood",(150,108,62),"plank"); block("dwood",(92,62,36),"plank")
block("log",(104,76,46),"log"); block("brick",(158,78,62),"brick",(190,180,168)); block("white",(222,224,222),"tile")
block("plaster",(208,200,180)); block("grass",(92,160,62),"speck",(70,135,50)); block("dirt",(128,92,62),"speck")
block("soil",(96,66,44),"log"); block("wheat",(215,178,62),"log"); block("green",(72,150,52),"speck")
block("leaf",(52,116,44),"speck"); block("sand",(214,196,140)); block("road",(66,68,72))
block("yellow",(232,184,40)); block("red",(196,62,48)); block("blue",(52,108,184)); block("orange",(218,118,40))
block("copper",(184,112,74),"tile"); block("iron",(188,192,196),"frame"); block("black",(30,32,38))
block("crate",(172,128,70),"frame",(96,68,38)); block("books",(120,90,60),"books"); block("glass",(150,205,225),"frame",(225,240,245))
block("water",(44,110,170),refl=.5); block("lamp",(255,224,150),"frame",(190,130,60),emit=1); block("cyan",(120,240,235),"frame",(30,90,100),emit=1)
block("glow",(255,120,50),"speck",(255,205,90),emit=1); block("alarm",(255,60,50),emit=.9); block("screen",(110,200,70),"map",(60,80,200),emit=.9)
block("portal",(122,50,210),"speck",(170,100,245),emit=1)

W = None
def box(x0,x1,y0,y1,z0,z1,n): W[max(x0,0):x1+1, max(y0,0):y1+1, max(z0,0):z1+1] = ID[n] if n else 0
def put(x,y,z,n): box(x,x,y,y,z,z,n)
def mirror(x,y,z,n): put(x,y,z,n); put(NX-1-x,y,z,n)
C = NX//2

def room(wall, floor, ceil, trim, lamp, height=13):
    box(0,NX-1,0,0,0,NZ-1,floor)
    for x in (4, NX-5): box(x,x,0,height,0,44,wall)
    box(4,NX-5,0,height,44,44,wall)
    box(4,NX-5,height,height,0,44,ceil)
    for z in range(8,44,7):
        for x in (5,NX-6): box(x,x,1,height-1,z,z,trim)
        box(5,NX-6,height-1,height-1,z,z,trim)
        mirror(6,4,z,lamp)
        for x in (C-7,C+7): put(x,height-1,z,lamp)
    for x in (C-8,C,C+8): box(x,x,1,height-1,43,43,trim)

def lantern(x,z,lamp="lamp",h=2): box(x,x,1,h,z,z,"log"); put(x,h+1,z,lamp)
def tree(x,z):
    box(x,x,1,4,z,z,"log"); box(x-2,x+2,4,5,z-2,z+2,"leaf"); box(x-1,x+1,6,6,z-1,z+1,"leaf")
def house(x0,z0,wall,roof):
    box(x0,x0+7,1,4,z0,z0+5,wall)
    for x in (x0,x0+7): box(x,x,1,4,z0,z0,"log")
    box(x0+3,x0+4,1,2,z0,z0,"dwood"); put(x0+1,2,z0,"lamp"); put(x0+6,2,z0,"lamp")
    for i in range(4): box(x0-1+i,x0+8-i,5+i,5+i,z0-1,z0+6,roof)
def land(ground="grass"):
    box(0,NX-1,0,0,0,NZ-1,ground)
    for x in range(NX):
        h = int(3+2.5*np.sin(x*.33)+1.5*np.sin(x*.9))
        box(x,x,1,max(h,1),NZ-4,NZ-1,"grass"); box(x,x,1,max(h-1,0),NZ-4,NZ-4,"dirt")
def path(n="cobble"): box(C-2,C+2,0,0,0,NZ-1,n)

SKY = {"day":((95,160,235),(198,226,250),.9,.55), "dusk":((66,60,125),(250,150,100),.7,.45),
       "night":((8,12,34),(34,50,90),.18,.3), "in":((12,16,22),(12,16,22),0,.34)}

def village():
    land(); path(); house(6,20,"plaster","red"); house(27,23,"wood","dwood"); house(9,36,"brick","dwood"); house(25,40,"plaster","blue")
    for z in (8,18,30): lantern(C-4,z); lantern(C+4,z)
    for x,z in ((3,14),(36,16),(37,34),(4,31),(18,48)): tree(x,z)
    return "day"
def gate():
    room("pillar","slate","teal","deep","cyan",15)
    box(C-4,C+4,1,10,43,43,"deep"); box(C-2,C+2,1,8,43,43,"portal")
    for z in (10,19,28): lantern(C-5,z,"cyan"); lantern(C+5,z,"cyan")
    box(C-1,C+1,0,0,0,43,"water"); box(C,C,10,13,22,22,"white")
    return "in"
def team():
    room("pillar","slate","teal","deep","cyan",14)
    for x in (C-12,C+6): box(x,x+6,4,9,43,43,"dteal"); box(x+1,x+5,5,8,43,43,"screen")
    box(C-3,C+3,1,1,25,31,"dwood"); box(C-2,C+2,2,2,26,30,"screen"); box(C-1,C+1,1,9,43,43,"portal")
    for z in (12,34): lantern(C-7,z,"cyan"); lantern(C+7,z,"cyan")
    return "in"
def library():
    room("books","dwood","wood","log","lamp",12)
    for z in (18,28,38):
        box(5,12,1,6,z,z,"books"); box(NX-13,NX-6,1,6,z,z,"books")
    box(C-4,C+4,1,1,24,27,"dwood"); put(C-3,2,25,"lamp"); put(C+3,2,25,"lamp"); box(C-2,C+2,4,8,43,43,"glass")
    return "in"
def zap():
    room("deep","slate","stone","iron","lamp")
    for x in (C-9,C-3,C+3):
        box(x,x+4,1,8,40,42,"iron"); box(x+1,x+3,5,6,39,39,"black"); put(x+1,7,39,"alarm"); put(x+3,7,39,"cyan")
        box(x+2,x+2,9,12,42,42,"copper"); box(x+2,x+2,0,0,6,39,"yellow")
    for z in range(10,38,9): box(5,6,1,4,z,z+3,"copper"); box(NX-7,NX-6,1,4,z,z+3,"copper"); mirror(7,3,z+1,"glow")
    return "in"
def wrench():
    room("brick","stone","deep","iron","lamp")
    box(C-3,C+3,0,0,0,40,"water"); box(C-4,C-4,1,1,0,40,"cobble"); box(C+4,C+4,1,1,0,40,"cobble")
    for y in (3,7,10):
        box(5,5,y,y,0,43,"copper"); box(NX-6,NX-6,y,y,0,43,"copper"); box(5,NX-6,y,y,42,42,"copper")
    for x in (C-9,C,C+9): box(x,x,1,10,42,42,"copper"); box(x-1,x+1,5,5,41,41,"red")
    box(C,C,3,6,41,41,"water")
    return "in"
def wheat():
    land("soil")
    for x in range(1,NX-1):
        for z in range(3,NZ-6):
            if x%6==2: put(x,0,z,"water")
            elif abs(x-C)>2: put(x,1,z,"wheat" if rng.random()<.8 else "green")
    path("dirt"); house(28,44,"wood","red"); tree(6,46); tree(14,49)
    box(C-9,C-9,1,4,20,20,"log"); box(C-10,C-8,3,3,20,20,"log"); put(C-9,5,20,"orange")
    return "day"
def hat():
    land("sand"); path("cobble")
    for x0,hgt in ((4,11),(27,8)):
        for x in range(x0,x0+10,3):
            for z in (26,32): box(x,x,1,hgt,z,z,"log")
        for y in range(3,hgt+1,3): box(x0,x0+9,y,y,26,32,"wood")
        box(x0,x0+9,1,hgt-3,34,34,"brick")
    box(C+2,C+2,1,16,42,42,"yellow"); box(C-9,C+5,16,16,42,42,"yellow"); box(C-8,C-8,11,15,42,42,"black"); box(C-9,C-7,9,10,41,43,"crate")
    for z in (10,17): mirror(C-4,1,z,"orange"); mirror(C-4,2,z,"white")
    return "day"
def factory():
    room("brick","slate","black","iron","lamp")
    for x in (C-8,C+6):
        box(x,x+2,1,1,4,38,"black"); box(x,x+2,1,4,38,41,"iron"); put(x+1,3,37,"glow")
        for z in range(8,36,6): put(x+1,2,z,"crate")
    for x in (C-3,C+1): box(x,x+2,1,6,40,43,"copper"); box(x+1,x+1,2,3,39,39,"glow")
    return "in"
def nut():
    room("stone","slate","dwood","log","lamp")
    for x,col in ((C-9,"red"),(C+5,"blue")):
        box(x,x+4,2,2,22,29,col); box(x,x+4,3,3,24,27,"glass"); box(x,x+4,4,4,24,27,col)
        for z in (22,28): box(x,x,1,1,z,z+1,"black"); box(x+4,x+4,1,1,z,z+1,"black")
        put(x+1,2,21,"lamp"); put(x+3,2,21,"lamp")
    for x in range(C-10,C+11,4): box(x,x+2,1,2,42,42,"crate"); box(x,x+1,5,6,43,43,"iron")
    return "in"
def bike():
    land(); box(C-5,C+5,0,0,0,NZ-1,"road")
    for z in range(2,NZ,6): box(C,C,0,0,z,z+2,"white")
    for i,z in enumerate((16,27,38)):
        house(3,z,("plaster","brick","wood")[i],"dwood"); house(30,z+3,("wood","plaster","brick")[i],"red")
    for z in (9,21,33,45): lantern(C-7,z,h=4); lantern(C+7,z,h=4)
    box(C+2,C+3,1,2,18,18,"crate")
    return "dusk"
def boxes():
    room("plaster","slate","dwood","iron","lamp")
    for x in (7,11,NX-13,NX-9):
        for z in range(10,40,4):
            for y in range(1,int(rng.integers(3,8))): box(x,x+1,y,y,z,z+1,"crate")
    for x in range(C-6,C+7,3): box(x,x+1,1,int(rng.integers(2,6)),41,43,"crate")
    box(C-2,C-2,0,0,0,40,"yellow"); box(C+2,C+2,0,0,0,40,"yellow")
    return "in"
def health():
    room("white","white","white","dteal","cyan",12)
    for z in (12,21,30):
        for x in (7,NX-12):
            box(x,x+4,1,1,z,z+2,"white"); box(x+1,x+4,2,2,z,z+2,"blue") if x<C else box(x,x+3,2,2,z,z+2,"blue")
    box(C-1,C+1,5,7,43,43,"red" ); put(C-1,5,43,"white"); put(C+1,5,43,"white"); put(C-1,7,43,"white"); put(C+1,7,43,"white")
    for x in (C-9,C+7): box(x,x+2,4,8,43,43,"glass")
    return "in"
def shield():
    land(); path()
    box(2,NX-3,1,8,34,36,"deep")
    for x in range(2,NX-2,2): box(x,x,9,9,34,34,"deep")
    for x in (7,NX-12): 
        box(x,x+4,1,13,31,37,"cobble")
        for i in (0,2,4): put(x+i,14,31,"cobble")
        put(x+2,8,30,"lamp")
    box(C-2,C+2,1,6,34,36,None); box(C-2,C+2,1,5,38,38,"glow")
    for x in (C-4,C+4): put(x,4,33,"glow")
    for z in (10,20,28): lantern(C-4,z); lantern(C+4,z)
    for x,z in ((5,18),(35,20)): tree(x,z)
    return "night"
def clean():
    room("white","slate","white","teal","cyan",12)
    box(C-6,C+6,0,0,16,34,"water"); box(C-7,C+7,1,1,35,35,"white")
    box(C-7,C-7,1,1,16,34,"white"); box(C+7,C+7,1,1,16,34,"white")
    for x in (C-10,C-4,C+2,C+8): box(x,x+2,3,8,43,43,"glass")
    for x in (C-11,C+11): box(x,x,1,1,20,20,"wood"); put(x,2,20,"leaf"); put(x,1,32,"yellow")
    return "in"
def pin():
    land()
    for x in range(NX):
        for z in range(24,NZ):
            h=int((z-24)*.2+2.2*np.sin(x*.27+1)+1.8*np.sin(z*.3)+1.2*np.sin((x+z)*.19))
            if h>0 and abs(x-C)>2+(z-24)//8: box(x,x,1,h,z,z,"dirt"); put(x,h,z,"grass")
    path("dirt"); box(C+4,C+4,1,4,14,14,"log"); box(C+4,C+6,4,5,14,14,"red")
    for x,z in ((C-5,11),(C-7,21),(C+8,23)): box(x,x,1,2,z,z,"white"); put(x,3,z,"red")
    for x,z in ((8,17),(33,19),(12,27),(30,30)): tree(x,z)
    return "day"
def gear():
    room("copper","slate","deep","iron","lamp")
    for cx in (C-8,C+8):
        for x in range(cx-5,cx+6):
            for y in range(1,12):
                r=np.hypot(x-cx,y-6)
                if 2<r<=4 or (4<r<=5.3 and (x-cx)*(y-6)%2==0): put(x,y,42,"iron")
        put(cx,6,42,"glow")
    box(C-2,C+2,1,5,38,42,"iron"); box(C-1,C+1,3,4,37,37,"screen")
    return "in"
def screen():
    room("black","dwood","white","dteal","cyan",13)
    box(C-4,C+4,3,10,43,43,"dteal"); box(C-3,C+3,4,9,43,43,"screen")
    for x in (5,NX-6):
        for z in (14,24,34): box(x,x,3,9,z-1,z+4,"dteal"); box(x,x,4,8,z,z+3,"screen")
    for x in (C-9,C+9): box(x,x,1,11,40,42,"white"); box(x,x,3,9,39,39,"lamp")
    box(C-4,C+4,1,1,24,29,"white"); box(C-4,C+4,2,2,24,29,"dwood"); box(C,C,0,0,0,23,"wood")
    return "in"
def tools():
    room("wood","cobble","dwood","log","lamp",12)
    for x in range(C-11,C+9,5):
        box(x,x+2,1,2,41,43,"crate"); put(x+1,3,42,("iron","copper","glow","red")[(x//5)%4])
    box(C-3,C+3,5,8,43,43,"books"); box(C-3,C+3,1,1,26,29,"dwood"); put(C+3,2,27,"lamp")
    for x in (7,NX-8): box(x,x,1,3,20,26,"crate")
    return "in"

SCENES = dict(village=village,gate=gate,team=team,library=library,zap=zap,wrench=wrench,wheat=wheat,hat=hat,factory=factory,
    nut=nut,bike=bike,box=boxes,health=health,shield=shield,clean=clean,pin=pin,gear=gear,screen=screen,tools=tools)

def trace(o, d, steps=130):
    """Voxel ray march. Returns block id, distance and face axis for every ray."""
    n = len(d); d = np.where(np.abs(d)<1e-6, 1e-6, d)
    cell = np.floor(o).astype(int); st = np.sign(d).astype(int); dt = np.abs(1/d)
    tm = (cell + (st>0) - o) / d
    hit = np.zeros(n,int); dist = np.full(n,1e9); axis = np.zeros(n,int); live = np.arange(n)
    for _ in range(steps):
        if not len(live): break
        a = np.argmin(tm[live],1); t = tm[live,a]
        cell[live,a] += st[live,a]; tm[live,a] += dt[live,a]
        c = cell[live]; inside = ((c>=0)&(c<(NX,NY,NZ))).all(1)
        v = np.zeros(len(live),int); v[inside] = W[tuple(c[inside].T)]
        h = v>0; idx = live[h]; hit[idx]=v[h]; dist[idx]=t[h]; axis[idx]=a[h]
        live = live[~h & inside]
    return hit, dist, axis

def shade(o, d, sky, lamps, bounce=True):
    hit, dist, axis = trace(o, d)
    top, hor, sun, amb = SKY[sky]
    k = np.clip(d[:,1]*2.2,0,1)[:,None]; col = np.array(hor)*(1-k)+np.array(top)*k
    if sky != "in":  # square clouds or stars
        up = d[:,1]>.05; u = d[:,0]/np.maximum(d[:,1],.05); v = d[:,2]/np.maximum(d[:,1],.05)
        h = np.abs(np.sin(np.floor(u*(1.3 if sky!="night" else 25))*12.9+np.floor(v*(2.2 if sky!="night" else 25))*78.2)*43758.5)%1
        m = up & (h > (.86 if sky!="night" else .996)) & (hit==0)
        col[m] = col[m]*.35 + np.array((245,247,250) if sky!="night" else (235,235,255))*.65
    i = np.nonzero(hit)[0]
    p = o[i] + d[i]*dist[i,None]; a = axis[i]; r = np.arange(len(i))
    normal = np.zeros((len(i),3)); normal[r,a] = -np.sign(d[i,a])
    f = p - np.floor(p + 1e-4*normal*0)
    u = np.where(a==0, f[:,2], f[:,0]); v = np.where(a==1, f[:,2], 1-f[:,1])
    base = np.array(TEX)[hit[i], (np.clip(v,0,.999)*16).astype(int), (np.clip(u,0,.999)*16).astype(int)]
    # soft darkening at block edges gives each cube its shape
    edge = np.minimum(np.minimum(u,1-u), np.minimum(v,1-v)); base *= (.88+.12*np.clip(edge*9,0,1))[:,None]
    face = np.where(a==1, np.where(normal[:,1]>0,1.,.6), np.where(a==0,.72,.86))
    light = (amb*face)[:,None]*np.ones((1,3))
    q = p + normal*.02
    if sun:
        s = np.array((-.45,.8,-.4)); s/=np.linalg.norm(s)
        lit = np.maximum(normal@s,0); free = trace(q, np.tile(s,(len(q),1)), 45)[0]==0
        light += (sun*lit*free)[:,None]*np.array((1.,.95,.84) if sky!="night" else (.55,.65,1.))
    for pos, c, power in lamps:
        to = pos - q; l = np.linalg.norm(to,axis=1); ndl = np.clip((to*normal).sum(1)/np.maximum(l,.01),0,1)
        light += (power*(.25+.75*ndl)/(1+.13*l*l))[:,None]*c
    e = np.array(EMIT)[hit[i]][:,None]
    out = base*np.minimum(light,1.55)*(1-e) + base*1.08*e
    refl = np.array(REFL)[hit[i]]*(a==1)
    if bounce and refl.any():
        m = refl>0; rd = d[i][m].copy(); rd[:,1]*=-1
        rc = shade(q[m], rd, sky, lamps, False)
        out[m] = out[m]*(1-refl[m,None]) + rc*refl[m,None]
    fog = np.clip((dist[i]-22)/55,0,.75 if sky!="in" else .55)[:,None]
    col[i] = out*(1-fog) + np.array(hor)*fog
    return col

def render(name, w=1280, h=720):
    global W
    W = np.zeros((NX,NY,NZ),int); sky = SCENES[name]()
    lamps = []
    for n in ("lamp","cyan","glow","portal","alarm"):
        pts = np.argwhere(W==ID[n])
        if not len(pts): continue
        c = TEX[ID[n]].mean((0,1)); c = c/c.max()
        step = max(1, len(pts)//14)
        lamps += [(pt+.5, c, 1.25 if sky in("in","night") else .5) for pt in pts[::step]]
    cam = np.array((C+.5, 5.4 if sky!="in" else 4.8, .7))
    y, x = np.mgrid[0:h,0:w]; sw = w*2//1
    d = np.stack(((x+.5-w/2)/(w*.56), (h*.5-(y+.5))/(w*.56) - (.02 if sky!="in" else -.04), np.ones((h,w))),-1).reshape(-1,3)
    d /= np.linalg.norm(d,axis=1)[:,None]
    img = np.concatenate([shade(np.tile(cam,(len(c),1)), c, sky, lamps) for c in np.array_split(d,12)])
    img = img.reshape(h,w,3)
    yy = ((x-w/2)/(w/2))**2 + ((y-h/2)/(h/2))**2
    img *= (1-.2*np.clip(yy-.3,0,1))[...,None]
    # sky is left transparent so the page can animate it
    alpha = np.full((h,w),255,np.uint8)
    if sky != "in":
        solid = np.concatenate([trace(np.tile(cam,(len(c),1)), c)[0]>0 for c in np.array_split(d,12)])
        alpha = (solid.reshape(h,w)*255).astype(np.uint8)
    Image.fromarray(np.dstack((np.clip(img,0,255).astype(np.uint8), alpha)), "RGBA").save(OUT/f"{name}.webp", quality=82, method=6)
    # screen positions of visible lamps, for the flicker effect
    off = .02 if sky!="in" else -.04; glows = []
    for n in ("lamp","cyan","glow","portal","alarm"):
        pts = np.argwhere(W==ID[n])
        if not len(pts): continue
        to = pts+.5-cam; to /= np.linalg.norm(to,axis=1)[:,None]
        hit = trace(np.tile(cam,(len(pts),1)), to)[0]
        c = TEX[ID[n]].mean((0,1)); c = (c/c.max()*255).astype(int).tolist()
        for pt,hh in zip(pts+.5-cam, hit):
            if hh!=ID[n] or pt[2]<1: continue
            gx = .5+pt[0]/pt[2]*.56; gy = .5-(pt[1]/pt[2]+off)*.56*w/h
            if 0<gx<1 and 0<gy<1: glows.append([round(float(gx),3), round(float(gy),3), round(float(min(.09,.9/pt[2])),3), c])
    glows.sort(key=lambda g:-g[2]); return dict(sky=sky, glows=glows[:18])

if __name__ == "__main__":
    f = OUT/"scenes.json"; info = json.loads(f.read_text()) if f.exists() else {}
    for s in sys.argv[1:] or SCENES: info[s] = render(s)
    f.write_text(json.dumps(info, separators=(",",":")))
