"""sg90_3_convex：アームの関節の部品（凸）。下の台のピンで前の部品にはめ、立てた板に SG90 が入るくぼみがある。
-x の側に半円の出っ張りがある。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-12.75,14.75)        # 外形（x）
Y=(-10.0,10.0)          # 下の台（y）
BASE_Z=(3.0,8.0)        # 下の台（z）。下にピンが出る
PLATE_Y=-1.45           # 立てた板の +y の面（-y の面は台と同じ）
TOP=48.0                # 板の上の面（z）
PIN_C=(1.0,5.0)         # 下のピンの中心（x,y）
SERVO_Y=-3.45           # サーボのくぼみの底（y）。-y の面から掘る
# サーボのくぼみ（x,z の多角形）：本体と、上下の耳が入る切り欠き。右上の角は残す
SERVO=[(-9.75,16.25),(7.8,16.25),(7.8,11.55),(10.7,11.55),(10.7,16.25),(14.75,16.25),(14.75,39.75),
       (10.7,39.75),(10.7,44.45),(7.8,44.45),(7.8,39.75),(0.25,39.75),(0.25,TOP),(-9.75,TOP)]
HOLES=[(-7.75,11.8,3.5),(4.25,11.8,3.5),(4.25,44.2,6.55)]  # -y の面から掘る穴（x,z,深さ）
HOLE_R=2.5
TAB_C=32.5              # -x の半円の中心（z）。y=-10 の面から +y の側の半円
TAB_R=5.0
TAB_X=-14.75            # 半円の出っ張りの端（x）
def make():
    s=fuse(box(X[0],Y[0],BASE_Z[0],X[1],Y[1],BASE_Z[1]),box(X[0],Y[0],BASE_Z[1],X[1],PLATE_Y,TOP))
    s=cut(s,prism('y',SERVO,Y[0],SERVO_Y))
    s=cut(s,*[cyl('y',(x,z),HOLE_R,Y[0],Y[0]+d) for x,z,d in HOLES])
    tab=common(cyl('x',(Y[0],TAB_C),TAB_R,TAB_X,X[0]),box(TAB_X,Y[0],TAB_C-TAB_R,X[0],Y[0]+TAB_R,TAB_C+TAB_R))
    return clean(fuse(s,tab,pin('z',PIN_C,BASE_Z[0],-1)))
PRINT_DOWN='-x'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/sg90_3_convex.step',f'{out}/sg90_3_convex.stl')
