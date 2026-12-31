"""pan_plate_top：パンのサーボのホーンにのせる円い板。上に tilt_post をピンで留める。
向きは印刷の向き（下の面が z=0、ホーンをはめるくぼみが上）。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
R=32.9                    # 板の半径
H=10.0                    # 板の厚さ
RECESS_R,RECESS_H=31.3,3.5        # 下の面のくぼみ（パンの台の上の縁が入る）
CENTER_R=6.75             # 真ん中の穴（ホーンの軸）
HORN_C_R,HORN_END_R,HORN_END=6.7175,4.25,25.25   # ホーンの形：真ん中の円（接線を引く円）・先の円の半径、先の円の中心までの距離（元の部品の値）
HORN_FLOOR=5.0            # ホーンのくぼみの底（z）
PIN_HOLE_R,PIN_HOLE_D=2.5,3.5     # tilt_post のピン（直径5 mm）の穴
PIN_HOLES=[(25.0*math.cos(math.radians(a)),25.0*math.sin(math.radians(a))) for a in (45,135,225,315)]
def make():
    s=cyl('z',(0,0),R,0,H)
    s=cut(s,cyl('z',(0,0),RECESS_R,-1,RECESS_H),cyl('z',(0,0),CENTER_R,-1,H+1))
    horn=fuse(hull2('z',(0,0),HORN_C_R,(HORN_END,0),HORN_END_R,HORN_FLOOR,H+1),hull2('z',(0,0),HORN_C_R,(-HORN_END,0),HORN_END_R,HORN_FLOOR,H+1))
    s=cut(s,horn,*[cyl('z',p,PIN_HOLE_R,H-PIN_HOLE_D,H+1) for p in PIN_HOLES])
    return s
PRINT_DOWN='+z'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'
    s=save(print_pose(make(),PRINT_DOWN),f'{out}/pan_plate_top.step',f'{out}/pan_plate_top.stl'); print('pan_plate_top volume %.1f'%volume(s))
