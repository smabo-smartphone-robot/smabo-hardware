"""tilt_holder_bottom：チルトの台の下の板。底の板の -x の端に、U 字の塔を立てる。
向きは印刷の向き（底の板が z=0）。塔は外形の箱から、内の空間・溝・穴を引いて作る。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
PX,PY,PT=39.85,39.8,2.0   # 底の板の半分の大きさ（x,y）と厚さ
WIN_X=(-7.0,7.1)          # 底の板の四角い穴（x）
WIN_Y=(-17.4,12.6)        # 底の板の四角い穴（y）
TX=(-36.5,-22.0)          # 塔（x）
TY=(-37.3,26.7)           # 塔（y）
TOP=48.55                 # 塔の上の端（z）
BACK=-32.0                # 奥の壁の内の面（x）
ARM_L=-26.0               # -y の腕の内の面（y）
ARM_R=15.0                # +y の腕の内の面（y）
LOW_L,LOW_R=10.3,10.35    # 腕の下の塊の上の面（-y の側・+y の側）
CH_Z=(2.13,10.35)         # 下を斜めに抜ける通り道（z）
CH_L=(-7.297,-5.266)      # 通り道の -y の縁（x=TX[0] と x=TX[1] での y）
CH_R=(17.297,15.266)      # 通り道の +y の縁（x=TX[0] と x=TX[1] での y）
GAP_Z=(15.3,19.8)         # +y の腕の切れ目（z）
SLOT_Z=(38.3,43.3)        # 腕の溝（z）
SLOT_L,SLOT_R=-33.5,22.5  # 腕の溝の奥（y）
HOLES=[(-33.0,29.35),(23.0,29.35)]   # はめ込み用の穴（y,z）。x=TX[1] の面から
HOLE_R,HOLE_D=2.5,3.5
BOSS_C,BOSS_R,BOSS_Z=(-22.0,5.0),4.0,8.55   # チルトの軸（中心・半径・上の端）。直径8
CONE_R,CONE_Z=7.0,4.35                      # 軸の根元の円すい（板の上の面での半径と、軸の半径になる z）
def make():
    plate=cut(box(-PX,-PY,0,PX,PY,PT),box(WIN_X[0],WIN_Y[0],-1,WIN_X[1],WIN_Y[1],PT+1))
    t=box(TX[0],TY[0],PT,TX[1],TY[1],TOP)
    e=TX[1]+1                                          # 塔の +x の端の外
    def edge(c,x):                                     # 通り道の縁の y（x での値）
        return c[0]+(c[1]-c[0])*(x-TX[0])/(TX[1]-TX[0])
    x0=TX[0]-1
    ch=prism('z',[(x0,edge(CH_L,x0)),(e,edge(CH_L,e)),(e,edge(CH_R,e)),(x0,edge(CH_R,x0))],CH_Z[0],CH_Z[1])
    t=cut(t,box(BACK,ARM_L,LOW_R,e,ARM_R,TOP+1),       # 内の空間
            box(BACK,ARM_L,LOW_L,e,0.0,LOW_R),         # -y の側の塊は少し低い
            ch,
            box(BACK,ARM_R,GAP_Z[0],e,TY[1]+1,GAP_Z[1]),
            box(BACK,SLOT_L,SLOT_Z[0],e,ARM_L,SLOT_Z[1]),
            box(BACK,ARM_R,SLOT_Z[0],e,SLOT_R,SLOT_Z[1]),
            *[cyl('x',h,HOLE_R,TX[1]-HOLE_D,e) for h in HOLES])
    root=BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(BOSS_C[0],BOSS_C[1],PT-0.5),gp_Dir(0,0,1)),CONE_R,BOSS_R,CONE_Z-(PT-0.5)).Shape()
    s=fuse(plate,clean(t),cyl('z',BOSS_C,BOSS_R,PT-0.5,BOSS_Z),root)
    return clean(s)
if __name__=='__main__':
    o=sys.argv[1] if len(sys.argv)>1 else '.'
    s=save(make(),f'{o}/tilt_holder_bottom.step',f'{o}/tilt_holder_bottom.stl'); print('tilt_holder_bottom volume %.1f'%volume(s))
