"""raspi_camera_stand_front：Raspberry Pi のカメラの台の、前の板。真ん中に大きな丸い穴があり、手前に立てた板の溝にカメラの板を差しこむ。
下の面の4本のピン（先と根元を丸めたもの）と、上の面の4つの穴で、ほかの板と重ねる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
PLATE=(-25.0,-25.0,75.0,75.0)   # 板（x0,y0,x1,y1）
T=5.0                   # 厚さ（z）
CENTER_HOLE=((25.0,25.0),30.0)  # 真ん中の穴（中心、半径）
STAND=(11.0,39.0,-30.0,38.0)    # 立てた板：x の範囲、-y の面、上の面（z）。+y の面は板の縁
SLOT=(13.875,36.125,15.0)       # 立てた板の溝：前から後ろまでぬける幅（x）と、下の端（z）
GROOVE=(12.375,37.625,-28.46,-26.54)    # 溝の両側の、カメラの板の縁が入る細い溝（x の範囲、y の範囲）
CORNERS=[(-7.0,-7.0),(-7.0,57.0),(57.0,-7.0),(57.0,57.0)]   # ピンと穴の中心（x,y）
HOLE_R,HOLE_D=2.5,3.5   # 上の面の穴
def make():
    x0,y0,x1,y1=PLATE
    s=fuse(box(x0,y0,0,x1,y1,T),box(STAND[0],STAND[2],0,STAND[1],y0,STAND[3]))
    s=cut(s,cyl('z',*CENTER_HOLE,0,T),box(SLOT[0],STAND[2],SLOT[2],SLOT[1],y0,STAND[3]),box(GROOVE[0],GROOVE[2],SLOT[2],GROOVE[1],GROOVE[3],STAND[3]),
          *[cyl('z',c,HOLE_R,T-HOLE_D,T) for c in CORNERS])
    s=clean(fuse(s,*[pin16('z',c,0.0,-1) for c in CORNERS]))
    for c in CORNERS: s=root_fillet(s,'z',c,0.0)
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/raspi_camera_stand_front.step',f'{out}/raspi_camera_stand_front.stl')
