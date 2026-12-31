"""sg90_5_concave：アームの先の関節の部品（凹）。門の形の枠で、上に窓がある。
-y の面に穴と、左右の脚に相手の部品が入る丸い切り欠きがある。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
Y=4.275                 # 厚さの半分（y）
# 枠の外形（x,z）：左右の脚と足、上の梁
FRAME=[(-26.0,0.0),(-16.0,0.0),(-16.0,39.0),(16.0,39.0),(16.0,0.0),(26.0,0.0),(26.0,10.0),(21.0,10.0),
       (21.0,69.0),(-20.5,69.0),(-20.5,10.0),(-26.0,10.0)]
WINDOW=(-12.75,54.4,13.25,67.0)     # 上の窓（x0,z0,x1,z1）
HOLES=[(-21.0,5.0,3.5),(21.0,5.0,3.5),(-10.75,49.0,3.0),(9.25,49.0,3.0)]   # -y の面から掘る穴（x,z,深さ）
HOLE_R=2.5
CUT_Z=17.0              # 脚の丸い切り欠きの中心（z）。中心は -y の面の上
L_CUT=(-19.0,-16.0,5.25,12.0)       # 左の脚：x の範囲、半径、下の端（z）
R_CUT_X=(16.0,21.0)     # 右の脚の丸い切り欠き（x）
R_CUT_R=4.0
R_SLOT_X=17.5           # 右の脚で、上へ伸びる溝が始まる x（ここから +x の端まで）
R_SLOT_TOP=(32.5,2.0)   # 溝の上の端の丸（中心の z、半径）
def make():
    s=cut(prism('y',FRAME,-Y,Y),box(WINDOW[0],-Y,WINDOW[1],WINDOW[2],Y,WINDOW[3]))
    s=cut(s,*[cyl('y',(x,z),HOLE_R,-Y,-Y+d) for x,z,d in HOLES])
    return leg_cuts(s)
def leg_cuts(s):
    """左右の脚の丸い切り欠き（sg90_4_convex も同じ）"""
    x0,x1,r,zb=L_CUT
    s=cut(s,common(cyl('x',(-Y,CUT_Z),r,x0,x1),box(x0,-Y-r,zb,x1,-Y+r,CUT_Z+r)))
    # 右の脚：丸を、溝の斜めの辺で切った形と、上へ伸びる溝
    p0=(-Y+R_CUT_R,CUT_Z); p1=(-Y+R_SLOT_TOP[1],R_SLOT_TOP[0])      # 斜めの辺の下と上の端（y,z）
    big=50.0; dy,dz=p1[0]-p0[0],p1[1]-p0[1]
    left=prism('x',[(p0[0]-dy*big,p0[1]-dz*big),(p0[0]+dy*big,p0[1]+dz*big),(-Y-big,p0[1]+dz*big),(-Y-big,p0[1]-dz*big)],*R_CUT_X)
    s=cut(s,common(cyl('x',(-Y,CUT_Z),R_CUT_R,*R_CUT_X),left))
    slot=fuse(prism('x',[(-Y,CUT_Z),p0,p1,(-Y,R_SLOT_TOP[0])],R_SLOT_X,R_CUT_X[1]),cyl('x',(-Y,R_SLOT_TOP[0]),R_SLOT_TOP[1],R_SLOT_X,R_CUT_X[1]))
    return cut(s,slot)
PRINT_DOWN='+y'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/sg90_5_concave.step',f'{out}/sg90_5_concave.stl')
