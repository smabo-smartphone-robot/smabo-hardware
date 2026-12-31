"""padding_plate：base の四角い穴をふさぐ板。差し込む所は中まで詰まった塊。
向きは印刷の向き（板が x=4..6、差し込む塊が -x の側）。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
T=2.0                     # 板の厚さ
W=100.0                   # 板の幅と高さ（y と z）
X0=4.0                    # 板の内側の面の位置（x）
PLUG_W,PLUG_H,PLUG_D=65.0,61.0,10.0   # 差し込む塊の幅（y）・高さ（z）・奥行き（x）
PLUG_Z0=19.5              # 塊の下の端（z）
PIN_CLEAR_R=5.0           # ピンのまわりで塊を逃がす半径
PINS=[(y,z) for y in (-32.0,32.0) for z in (18.0,82.0)]   # 位置決めのピン（元の部品と同じ位置）
def make():
    plate=box(X0,-W/2,0,X0+T,W/2,W)
    plug=box(X0-PLUG_D,-PLUG_W/2,PLUG_Z0,X0,PLUG_W/2,PLUG_Z0+PLUG_H)
    plug=cut(plug,*[cyl('x',p,PIN_CLEAR_R,X0-PLUG_D-1,X0) for p in PINS])
    s=fuse(plate,plug,*[pin16('x',p,X0,-1) for p in PINS])
    for p in PINS: s=root_fillet(s,'x',p,X0)
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'
    s=save(make(),f'{out}/padding_plate.step',f'{out}/padding_plate.stl'); print('padding_plate volume %.1f'%volume(s))
