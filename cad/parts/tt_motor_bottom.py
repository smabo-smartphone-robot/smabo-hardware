"""tt_motor_bottom：TT モーターの台車の底の板（100×100 mm、厚さ 5 mm）。真ん中に、上が細くなった窓がある。窓の上の角は、ピンのまわりを丸く残す。
-x の面に部品を留める穴があり、+x の面の4本のピン（先と根元を丸めたもの）で台車にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-4.0,1.0)            # 厚さ（x）
Y=50.0                  # 外形の半分（y）
H=100.0                 # 高さ（z）
WINDOW=(33.7,28.0,67.5) # 窓の下の広い部分：y の半分、z の範囲
WINDOW_TOP=(27.5,80.0)  # 窓の上の細い部分：y の半分、上の端（z）
PIN_KEEP_R=5.5          # 窓の角で、ピンのまわりに残す丸の半径（中心はピンの中心）
PINS=[(-32.0,18.0),(32.0,18.0),(-32.0,82.0),(32.0,82.0)]  # +x の面のピンの中心（y,z）
HOLES=[(0.0,4.0),(0.0,14.0)]    # -x の面の穴の中心（y,z）
HOLES_WIDE=[(-39.25,14.5),(39.25,14.5),(-39.25,22.0),(39.25,22.0),(-40.0,73.5),(40.0,73.5),(-40.0,85.5),(40.0,85.5),(0.0,86.0),(0.0,96.0)]  # 少し太い穴の中心（y,z）
HOLE_R,HOLE_WIDE_R,HOLE_D=2.5,2.55,3.5
def make():
    x0,x1=X
    win=fuse(box(x0,-WINDOW[0],WINDOW[1],x1,WINDOW[0],WINDOW[2]),box(x0,-WINDOW_TOP[0],WINDOW[2],x1,WINDOW_TOP[0],WINDOW_TOP[1]))
    win=cut(win,*[cyl('x',c,PIN_KEEP_R,x0,x1) for c in PINS])
    s=cut(box(x0,-Y,0,x1,Y,H),win,*[cyl('x',c,HOLE_R,x0,x0+HOLE_D) for c in HOLES],*[cyl('x',c,HOLE_WIDE_R,x0,x0+HOLE_D) for c in HOLES_WIDE])
    s=clean(fuse(s,*[pin16('x',c,x1,+1) for c in PINS]))
    for c in PINS: s=root_fillet(s,'x',c,x1)
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/tt_motor_bottom.step',f'{out}/tt_motor_bottom.stl')
