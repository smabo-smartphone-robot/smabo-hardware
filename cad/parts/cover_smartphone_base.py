"""cover_smartphone_base：スマホの押さえ（smartphone_*）を取り付ける板（100×100 mm、厚さ 10 mm）。
+y の面に、押さえのピンが入る8つの穴（入口を面取り）がある。-y の面の4本のピン（先と根元を丸めたもの）で箱の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=50.0                  # 外形の半分（x）
Y=(-3.5,6.5)            # 厚さ（y）
H=100.0                 # 高さ（z）
HOLES=[(-25.0,50.0),(-15.0,50.0),(15.0,50.0),(25.0,50.0),(0.0,25.0),(0.0,35.0),(0.0,65.0),(0.0,75.0)]  # +y の面の穴の中心（x,z）
HOLE_R,HOLE_D,HOLE_CHAMFER=2.5,5.0,0.4
PINS=[(0.0,6.0),(0.0,94.0),(-44.0,50.0),(44.0,50.0)]   # -y の面のピンの中心（x,z）
def make():
    s=cut(box(-X,Y[0],0,X,Y[1],H),*[hole('y',c,Y[1],-1,HOLE_R,HOLE_D,HOLE_CHAMFER) for c in HOLES])
    s=clean(fuse(s,*[pin16('y',c,Y[0],-1) for c in PINS]))
    for c in PINS: s=root_fillet(s,'y',c,Y[0])
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/cover_smartphone_base.step',f'{out}/cover_smartphone_base.stl')
