"""sg90_4_convex：アームの関節の部品（凸）。下は sg90_5_concave と同じ門の形の脚で、上の板に SG90 が入るくぼみがある。
-x の側に半円の出っ張りがある。"""
import sys,os,runpy; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
_legs=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sg90_5_concave.py'))['leg_cuts']
Y=4.275                 # 厚さの半分（y）
TOP=84.0                # 上の板の上の面（z）
# 外形（x,z）：左右の脚と足、梁、上の板
FRAME=[(-26.0,0.0),(-16.0,0.0),(-16.0,39.0),(16.0,39.0),(16.0,0.0),(26.0,0.0),(26.0,10.0),(21.0,10.0),(21.0,44.0),
       (10.5,44.0),(10.5,TOP),(-17.0,TOP),(-17.0,44.0),(-20.5,44.0),(-20.5,10.0),(-26.0,10.0)]
SERVO_Y=2.275           # サーボのくぼみの底（y）。-y の面から掘る
# サーボのくぼみ（x,z の多角形）：本体と、上下の耳が入る切り欠き。右上の角は残す
SERVO=[(-14.0,52.25),(3.55,52.25),(3.55,47.55),(6.45,47.55),(6.45,52.25),(10.5,52.25),(10.5,75.75),
       (6.45,75.75),(6.45,80.45),(3.55,80.45),(3.55,75.75),(-4.0,75.75),(-4.0,TOP),(-14.0,TOP)]
HOLES=[(-21.0,5.0,3.5),(21.0,5.0,3.5),(-12.0,47.8,3.5),(0.0,47.8,3.5),(0.0,80.2,6.55)]   # -y の面から掘る穴（x,z,深さ）
HOLE_R=2.5
TAB=(-19.0,-17.0,68.5,5.0)  # -x の半円の出っ張り：x の範囲、中心（z）、半径。-y の面から +y の側の半円
def make():
    s=prism('y',FRAME,-Y,Y)
    s=cut(s,prism('y',SERVO,-Y,SERVO_Y))
    s=cut(s,*[cyl('y',(x,z),HOLE_R,-Y,-Y+d) for x,z,d in HOLES])
    s=_legs(s)
    x0,x1,zc,r=TAB
    return clean(fuse(s,common(cyl('x',(-Y,zc),r,x0,x1),box(x0,-Y,zc-r,x1,-Y+r,zc+r))))
PRINT_DOWN='+y'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/sg90_4_convex.step',f'{out}/sg90_4_convex.stl')
