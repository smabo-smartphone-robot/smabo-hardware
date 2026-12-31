"""sg90_5_convex：アームの先の関節の部品（凸）。門の形の枠で、上に段のついた窓がある。
+y の面に、先がのこぎりの歯の形の板が出る。-y の面の4本のピンで相手の部品とつなぎ、左右の脚に丸い切り欠きがある。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
Y=5.5                   # 厚さの半分（y）
# 枠の外形（x,z）：左右の脚と足、上の梁
FRAME=[(-26.0,0.0),(-16.0,0.0),(-16.0,39.0),(16.0,39.0),(16.0,0.0),(26.0,0.0),(26.0,10.0),(20.5,10.0),
       (20.5,69.0),(-21.0,69.0),(-21.0,10.0),(-26.0,10.0)]
WINDOW_Z=(53.9,67.0)    # 上の窓（z）
# 窓の形（x,y）：段のついた形
WINDOW=[(-15.7,-Y),(17.2,-Y),(17.2,-2.6),(12.35,-2.6),(12.35,Y),(-3.35,Y),(-3.35,2.5),(-10.85,2.5),(-10.85,-0.8),(-15.7,-0.8)]
PINS=[(-21.0,5.0),(21.0,5.0),(-9.25,49.0),(10.75,49.0)]    # -y の面のピンの中心（x,z）
# +y の面の板（y=5.5..8.5）：下は半円、先はのこぎりの歯
TAB_Y=8.5
TAB_X=(-11.95,0.05)     # 板の左右の端（x）
TAB_R=6.0               # 下の半円と、左上の角の丸の半径
TAB_LOW=60.45           # 下の半円の中心（z）
TAB_CORNER=84.45        # 左上の角の丸の中心（z）。中心の x は板の中央
TEETH_Z=(76.45,90.45)   # 歯のある範囲（z）。2 mm ごとに山と谷
TOOTH=3.0               # 歯の深さ（x）
CUT_Z=17.0              # 脚の丸い切り欠きの中心（z）。中心は -y の面の上
R_CUT=(16.0,19.0,5.25)  # 右の脚：x の範囲、半径
L_CUT_X=(-21.0,-16.0)   # 左の脚の丸い切り欠き（x）
L_CUT_R=4.0
L_SLOT_X=-17.5          # 左の脚で、上へ伸びる溝がある x（-x の端からここまで）
L_SLOT_TOP=(32.5,2.0)   # 溝の上の端の丸（中心の z、半径）
def tab():
    cx=(TAB_X[0]+TAB_X[1])/2; z=TEETH_Z[0]; teeth=[]; k=0
    while z<TEETH_Z[1]-1e-9:
        z+=2.0; k+=1; teeth.append((TAB_X[1]-(TOOTH if k%2 else 0.0),z))
    poly=[(TAB_X[1],TAB_LOW),(TAB_X[1],TEETH_Z[0])]+teeth+[(cx,TEETH_Z[1]),(cx,TAB_CORNER),(TAB_X[0],TAB_CORNER),(TAB_X[0],TAB_LOW)]
    s=fuse(prism('y',poly,Y,TAB_Y),cyl('y',(cx,TAB_LOW),TAB_R,Y,TAB_Y))
    return fuse(s,common(cyl('y',(cx,TAB_CORNER),TAB_R,Y,TAB_Y),box(TAB_X[0],Y,TAB_CORNER,cx,TAB_Y,TAB_CORNER+TAB_R)))
def make():
    s=cut(prism('y',FRAME,-Y,Y),prism('z',WINDOW,*WINDOW_Z))
    s=cut(s,cyl('x',(-Y,CUT_Z),R_CUT[2],R_CUT[0],R_CUT[1]))
    # 左の脚：丸を溝の斜めの辺で切った形と、上へ伸びる溝
    p0=(-Y+L_CUT_R,CUT_Z); p1=(-Y+L_SLOT_TOP[1],L_SLOT_TOP[0]); big=50.0; dy,dz=p1[0]-p0[0],p1[1]-p0[1]
    left=prism('x',[(p0[0]-dy*big,p0[1]-dz*big),(p0[0]+dy*big,p0[1]+dz*big),(-Y-big,p0[1]+dz*big),(-Y-big,p0[1]-dz*big)],*L_CUT_X)
    s=cut(s,common(cyl('x',(-Y,CUT_Z),L_CUT_R,*L_CUT_X),left))
    s=cut(s,fuse(prism('x',[(-Y,CUT_Z),p0,p1,(-Y,L_SLOT_TOP[0])],L_CUT_X[0],L_SLOT_X),cyl('x',(-Y,L_SLOT_TOP[0]),L_SLOT_TOP[1],L_CUT_X[0],L_SLOT_X)))
    return fuse(s,tab(),*[pin('y',c,-Y,-1) for c in PINS])
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/sg90_5_convex.step',f'{out}/sg90_5_convex.stl')
