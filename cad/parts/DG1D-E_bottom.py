"""DG1D-E_bottom：DG01D-E の台車の底の板（100×100 mm、厚さ 5 mm）。真ん中に大きな窓があり、窓の角はピンのまわりを丸く残す。
+y の面に部品を留める穴があり、-y の面の4本のピン（先を面取りし、根元を丸めたもの）で台車にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=50.0                  # 外形の半分（x）
Y=(-1.0,4.0)            # 厚さ（y）
H=100.0                 # 高さ（z）
WINDOW=(33.7,20.0,80.0) # 窓：x の半分、z の範囲
PIN_KEEP_R=5.5          # 窓の角で、ピンのまわりに残す丸の半径（中心はピンの中心）
PINS=[(-32.0,18.0),(32.0,18.0),(-32.0,82.0),(32.0,82.0)]  # -y の面のピンの中心（x,z）
HOLES=[(0.0,96.0),(0.0,86.0),(-46.0,87.0),(-39.0,87.0),(39.0,87.0),(46.0,87.0),(-46.0,13.0),(-39.0,13.0),(39.0,13.0),(46.0,13.0)]   # +y の面の穴の中心（x,z）
HOLES_WIDE=[(0.0,14.0),(0.0,4.0)]   # 少し太い穴の中心（x,z）
HOLE_R,HOLE_WIDE_R,HOLE_D=2.5,2.55,3.5
def make():
    y0,y1=Y
    win=cut(box(-WINDOW[0],y0,WINDOW[1],WINDOW[0],y1,WINDOW[2]),*[cyl('y',c,PIN_KEEP_R,y0,y1) for c in PINS])
    s=cut(box(-X,y0,0,X,y1,H),win,*[cyl('y',c,HOLE_R,y1-HOLE_D,y1) for c in HOLES],*[cyl('y',c,HOLE_WIDE_R,y1-HOLE_D,y1) for c in HOLES_WIDE])
    s=clean(fuse(s,*[pin16('y',c,y0,-1,tip='chamfer') for c in PINS]))
    for c in PINS: s=root_fillet(s,'y',c,y0)
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/DG1D-E_bottom.step',f'{out}/DG1D-E_bottom.stl')
