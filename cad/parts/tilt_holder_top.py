"""tilt_holder_top：チルトの台の上の板。下の板の上に壁を立て、溝を切り、上に2本のピンを出す。
向きは印刷の向き（下の面が z=0、ピンが +z）。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X0,X1=-32.0,32.0          # 外形（x）
Y0,Y1=-19.27,19.27        # 外形（y）
FLOOR=4.5                 # 下の板の厚さ
TOP=14.5                  # 壁の上の面（z）
POCKET_X=(-20.3,20.7)     # 真ん中の空間（x）。+y の側は開いている
FRONT=-18.98              # 真ん中の空間の -y の端（前の薄い壁の内の面）
SLOT_A=(-13.98,-9.48)     # -x の端から抜ける溝（y）
SLOT_A_X1=20.7            # その溝の +x の端
SLOT_B=(9.02,14.02)       # 両端が止まった溝（y）
SLOT_B_X=(-27.8,28.2)     # その溝（x）
PINS=[(-28.3,0.07),(27.7,0.07)]   # ピン（x,y）
PIN_R=2.5                 # ピンの外接円の半径（正16角柱、角が x の向き）
PIN_L=3.0                 # ピンの長さ
def make():
    s=box(X0,Y0,0,X1,Y1,TOP)
    s=clean(cut(s,box(POCKET_X[0],FRONT,FLOOR,POCKET_X[1],Y1+1,TOP+1),
                  box(X0-1,SLOT_A[0],FLOOR,SLOT_A_X1,SLOT_A[1],TOP+1),
                  box(SLOT_B_X[0],SLOT_B[0],FLOOR,SLOT_B_X[1],SLOT_B[1],TOP+1)))
    ap=PIN_R*math.cos(math.pi/16)
    pins=[prism('z',[(p[0]+u,p[1]+v) for u,v in ngon(16,ap,-180/16)],TOP,TOP+PIN_L) for p in PINS]
    return clean(fuse(s,*pins))
PRINT_DOWN='-y'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    o=sys.argv[1] if len(sys.argv)>1 else '.'
    s=save(print_pose(make(),PRINT_DOWN),f'{o}/tilt_holder_top.step',f'{o}/tilt_holder_top.stl'); print('tilt_holder_top volume %.1f'%volume(s))
