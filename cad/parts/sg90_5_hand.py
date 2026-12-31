"""sg90_5_hand：ハンドの指。根元の丸に SG90 のサーボホーンの軸が通り、上の溝にホーンが入る。先は丸く、下の縁がのこぎりの歯の形。
位置は x の向きに -0.003 ずれている（もとの形のとおり）。"""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X0=-0.003               # 形全体の x のずれ
ROOT=(-12.0+X0,0.0)     # 根元の丸の中心（x,y）
W=6.0                   # 指の半分の幅（y）。根元の丸の半径も同じ
TIP=(12.0+X0,0.0)       # 先の丸の中心（x,y）。+y の側の 1/4 だけ丸い
TIP_X=18.0+X0           # 先の端（x）
TOOTH_Y=-3.0            # 歯の先（y）
TEETH_X=[18.0,16.0,14.0,12.0,10.0,8.0,6.0,4.0]   # 歯の山と谷の x（先から根元へ、山・谷のくり返し）
H=4.0                   # 厚さ（z）
HUB_R=4.0               # 根元の軸の穴の半径（貫通）
HORN_Z=2.5              # ホーンの溝の底（z）。上に開く
HORN_END=(3.5+X0,0.0)   # ホーンの溝の先の丸の中心（x,y）
HORN_END_R=2.0          # 溝の先の丸の半径
HORN_ROOT_W=4.0         # 溝の辺の根元の端（根元の丸の中心の x で、y=±この値）。辺はここから先の丸に接する
def make():
    teeth=[(x+X0,TOOTH_Y if k%2==0 else -W) for k,x in enumerate(TEETH_X)]
    poly=[(ROOT[0],W),(TIP[0],W),(TIP[0],0),(TIP_X,0)]+teeth+[(ROOT[0],-W)]
    s=fuse(prism('z',poly,0,H),cyl('z',ROOT,W,0,H),common(cyl('z',TIP,W,0,H),box(TIP[0],0,0,TIP_X,W,H)))
    return cut(s,cyl('z',ROOT,HUB_R,0,H),horn(HORN_Z,H))
def horn(z0,z1):
    """ホーンの溝：根元の (ROOT の x, ±HORN_ROOT_W) から、先の丸に接する2本の辺"""
    ex,ey=HORN_END; r=HORN_END_R; pts=[]
    for sg in (1,-1):
        px,py=ROOT[0],ROOT[1]+sg*HORN_ROOT_W; dx,dy=px-ex,py-ey; d=math.hypot(dx,dy)
        cand=[(ex+r*math.cos(math.atan2(dy,dx)+k*math.acos(r/d)),ey+r*math.sin(math.atan2(dy,dx)+k*math.acos(r/d))) for k in (1,-1)]
        pts.append(((px,py),max(cand,key=lambda t:sg*t[1])))   # 2つの接点のうち、外側（辺と同じ側）のもの
    (p0,t0),(p1,t1)=pts
    return fuse(prism('z',[p0,t0,t1,p1],z0,z1),cyl('z',HORN_END,r,z0,z1))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/sg90_5_hand.step',f'{out}/sg90_5_hand.stl')
