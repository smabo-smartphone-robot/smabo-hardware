"""tt_motor_stopper1：TT モーターを後ろから押さえる部品。上のくぼみにモーターの丸い端が入り、-x の面の2本のピンで箱の穴にはめる。
下のピンの2つの角だけが半径 0.4 mm で丸い（もとの形のとおり）。"""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-11.0,14.0)          # 外形（x）
Y=10.5                  # 外形の半分（y）
H=20.0                  # 高さ（z）
POCKET_Y=9.5            # くぼみの半分の幅（y）
ROUND_C=(1.5,0.0)       # くぼみの丸い端の中心（x,y）
ROUND_R=11.5            # くぼみの丸い端の半径（x の向きの長さもこれで決まる）
POCKET_Z=5.0            # くぼみの底（z）。上に開く
PINS=[(0.0,4.0),(0.0,16.0)]     # ピンの中心（y,z）
CORNER_R=0.4            # 下のピンの丸い角の半径
CORNERS=(-56.25,-33.75) # 丸い角の向き（ピンの中心から見た y-z 面の角度、度）
def make():
    s=box(X[0],-Y,0,X[1],Y,H)
    s=cut(s,common(box(X[0],-POCKET_Y,POCKET_Z,X[1],POCKET_Y,H),cyl('z',ROUND_C,ROUND_R,POCKET_Z,H)))
    p=pin('x',PINS[0],X[0],-1); R=2.5/math.cos(math.pi/16)
    pts=[(PINS[0][0]+R*math.cos(math.radians(a)),PINS[0][1]+R*math.sin(math.radians(a))) for a in CORNERS]
    edges=[]
    for u,v in pts:     # ピンの長さの向きの辺だけ（両端の頂点がどちらも同じ角にある辺）
        for e in edges_where(p,lambda x,y,z,u=u,v=v:abs(y-u)<1e-4 and abs(z-v)<1e-4):
            if not any(e.IsSame(f) for f in edges): edges.append(e)
    p=fillet(p,CORNER_R,edges)
    return fuse(s,p,pin('x',PINS[1],X[0],-1))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/tt_motor_stopper1.step',f'{out}/tt_motor_stopper1.stl')
