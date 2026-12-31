"""ld19_base：LD19（LiDAR）をのせる板。base の四角い穴にのせ、ピンで位置を決める。
向きは印刷の向き（板が x=-1..4、ピンが -x の側）。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
T=5.0                     # 板の厚さ
W=100.0                   # 板の幅と高さ（y と z）
X0=-1.0                   # 板の下の面（ピンの根元）の位置（x）
HOLE_R=2.5; HOLE_D=3.5    # LD19 の足を差す穴（直径5 mm、深さ3.5 mm）
HOLES=[(-29.9,58.5),(29.9,58.5),(0.0,19.8)]
PINS=[(y,z) for y in (-32.0,32.0) for z in (18.0,82.0)]   # 位置決めのピン（元の部品と同じ位置）
def make():
    s=box(X0,-W/2,0,X0+T,W/2,W)
    s=cut(s,*[cyl('x',h,HOLE_R,X0+T-HOLE_D,X0+T+1) for h in HOLES])
    s=fuse(s,*[pin16('x',p,X0,-1) for p in PINS])
    for p in PINS: s=root_fillet(s,'x',p,X0)
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'
    s=save(make(),f'{out}/ld19_base.step',f'{out}/ld19_base.stl'); print('ld19_base volume %.1f'%volume(s))
