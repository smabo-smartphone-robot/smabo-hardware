"""raspi_stand：Raspberry Pi を立てて取り付ける板（100×100 mm、厚さ 10 mm）。
-y の面に、Raspberry Pi の板の縁をかける4つのかぎ（下の2つは溝つき）と、ねじの6つの穴がある。
+y の面の4本のピン（先と根元を丸めたもの）で箱の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=50.0                  # 外形の半分（x）
Y=(-1.7535,8.2465)      # 厚さ（y）。もとの部品のとおり、原点から少しずれている
H=100.0                 # 高さ（z）
HOLES=[(-40.0,10.0),(40.0,10.0),(-40.0,90.0),(40.0,90.0),(-28.0,82.75),(33.0,82.75)]  # -y の面の穴の中心（x,z）
HOLE_R,HOLE_D=2.5,3.5
HOOK_X=[(-30.5,-25.5),(30.0,36.0)]  # かぎの x の範囲（左、右）
LOW_HOOK=(19.75,25.75,-11.2465)     # 下のかぎ：z の範囲、-y の端
LOW_GROOVE=(-8.7535,-6.7535,21.25)  # 下のかぎの溝：y の範囲、底（z）。上へ開く
GROOVE_X=[(-30.5,-25.5),(30.0,34.0)]    # 溝の x の範囲（左、右）。右は +x の端を残す
HIGH_HOOK=(72.75,78.75,-6.7535)     # 上のかぎ：z の範囲、-y の端
PINS=[(-32.0,18.0),(32.0,18.0),(-32.0,82.0),(32.0,82.0)]  # +y の面のピンの中心（x,z）
def make():
    y0,y1=Y
    s=box(-X,y0,0,X,y1,H)
    s=cut(s,*[cyl('y',c,HOLE_R,y0,y0+HOLE_D) for c in HOLES])
    for (x0,x1),(g0,g1) in zip(HOOK_X,GROOVE_X):
        low=cut(box(x0,LOW_HOOK[2],LOW_HOOK[0],x1,y0,LOW_HOOK[1]),box(g0,LOW_GROOVE[0],LOW_GROOVE[2],g1,LOW_GROOVE[1],LOW_HOOK[1]))
        s=fuse(s,low,box(x0,HIGH_HOOK[2],HIGH_HOOK[0],x1,y0,HIGH_HOOK[1]))
    s=clean(fuse(s,*[pin16('y',c,y1,+1) for c in PINS]))
    for c in PINS: s=root_fillet(s,'y',c,y1)
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/raspi_stand.step',f'{out}/raspi_stand.stl')
