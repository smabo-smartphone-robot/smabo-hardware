"""rp_lidar_a1_stand：RPLIDAR A1 をのせる台。板の上に4本の柱が立ち、柱の穴に LiDAR をねじで留める。
柱の根元は丸め、+y の縁にかかる丸めは縁で切る。真ん中に配線の穴があり、下の面の4本のピン（先と根元を丸めたもの）で板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
PLATE=(0.0,-20.0,100.0,80.0)    # 板（x0,y0,x1,y1）
T=5.0                   # 厚さ（z）
WIRE_HOLE=((50.0,30.0),10.0)    # 配線の穴（中心、半径）
POSTS=[(30.0,5.0),(70.0,5.0),(22.0,75.0),(78.0,75.0)]  # 柱の中心（x,y）
POST_R=7.5/math.sqrt(3)  # 柱の半径：二面幅 7.5 mm の六角形の角を通る円
POST_TOP=29.0           # 柱の上の面（z）
POST_FILLET=5.0         # 柱の根元の丸め
SCREW_R=5.5/math.sqrt(3) # 柱の穴の半径：二面幅 5.5 mm（M3 のナット）の六角形の角を通る円。穴の底は板の上の面
# 下の面のピンの中心（x,y）と、大きさ（平らな面までの距離）と向き（度）。もとの部品のとおり、1本ずつ少しちがう
PINS={(18.0,62.0):(2.513247,14.023996),(82.0,62.0):(2.507793,1.495099),(82.0,-2.0):(2.511628,13.392483),(18.0,-2.0):(2.539825,2.819109)}
def make():
    x0,y0,x1,y1=PLATE
    big=POST_R+POST_FILLET     # 丸めを、縁の外まで広い板の上で作ってから切る
    s=fuse(box(x0-big,y0-big,0,x1+big,y1+big,T),*[cyl('z',c,POST_R,T,POST_TOP) for c in POSTS])
    def at_root(x,y,z): return abs(z-T)<1e-6 and any(abs(math.hypot(x-c[0],y-c[1])-POST_R)<1e-4 for c in POSTS)
    s=fillet(s,POST_FILLET,edges_where(s,at_root))
    s=common(s,box(x0,y0,0,x1,y1,POST_TOP))    # 縁からはみ出した丸めを切る
    s=cut(s,cyl('z',*WIRE_HOLE,0,T),*[cyl('z',c,SCREW_R,T,POST_TOP) for c in POSTS])
    s=clean(fuse(s,*[pin16('z',c,0.0,-1,apothem=a,rot=r) for c,(a,r) in PINS.items()]))
    for c,(a,r) in PINS.items(): s=root_fillet(s,'z',c,0.0,apothem=a)
    return s
PRINT_DOWN='+y'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/rp_lidar_a1_stand.step',f'{out}/rp_lidar_a1_stand.stl')
