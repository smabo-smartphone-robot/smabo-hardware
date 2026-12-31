"""raspi_camera_stand_bottom：Raspberry Pi のカメラの台の、下の板。真ん中に大きな丸い穴があり、手前の舌の溝に前の板を差しこむ。
上の面の4本のピン（先を面取りし、根元を丸めたもの）と、下の面の4つの穴で、ほかの板と重ねる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
PLATE=(-100.0,-100.0,0.0,0.0)   # 板（x0,y0,x1,y1）
T=5.0                   # 厚さ（z）
CENTER_HOLE=((-50.0,-50.0),30.0)    # 真ん中の穴（中心、半径）
TAB=(-64.0,-138.0,-36.0)            # 手前の舌：x の範囲と、-y の端
SLOT=(-61.125,-38.875,-115.0)       # 舌の溝：上から下までぬける幅（x）と、奥の端（y）
GROOVE=(-62.625,-37.375,1.54,3.46)  # 溝の両側の、板の縁が入る細い溝（x の範囲、z の範囲）
CORNERS=[(-82.0,-82.0),(-82.0,-18.0),(-18.0,-18.0),(-18.0,-82.0)]   # ピンと穴の中心（x,y）
# ピンの大きさ（平らな面までの距離）と向き（度）。もとの部品のとおり、1本ずつ少しちがう
PIN_SHAPE={(-82.0,-82.0):(2.505733,22.486147),(-82.0,-18.0):(2.509758,12.110283),(-18.0,-18.0):(2.523215,21.354494),(-18.0,-82.0):(2.508057,10.479465)}
HOLE_R,HOLE_D=2.5,3.5   # 下の面の穴
def make():
    x0,y0,x1,y1=PLATE
    s=fuse(box(x0,y0,0,x1,y1,T),box(TAB[0],TAB[1],0,TAB[2],y0,T))
    s=cut(s,cyl('z',*CENTER_HOLE,0,T),box(SLOT[0],TAB[1],0,SLOT[1],SLOT[2],T),box(GROOVE[0],TAB[1],GROOVE[2],GROOVE[1],SLOT[2],GROOVE[3]),
          *[cyl('z',c,HOLE_R,0,HOLE_D) for c in CORNERS])
    s=clean(fuse(s,*[pin16('z',c,T,+1,apothem=PIN_SHAPE[c][0],rot=PIN_SHAPE[c][1],tip='chamfer') for c in CORNERS]))
    for c in CORNERS: s=root_fillet(s,'z',c,T,apothem=PIN_SHAPE[c][0])
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/raspi_camera_stand_bottom.step',f'{out}/raspi_camera_stand_bottom.stl')
