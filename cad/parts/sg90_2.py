"""sg90_2：アームの根元の円板。上の溝に SG90 のサーボホーンが入り、2つの穴で次の部品とつなぐ。下は大きくくぼむ。
中心は x=0.0067 にある（もとの形のとおり）。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
C=(0.0067,0.0)          # 円板の中心（x,y）
R=30.0                  # 円板の半径
H=7.0                   # 厚さ（z）
RECESS_R=27.5           # 下のくぼみの半径
RECESS_Z=2.0            # 下のくぼみの天井（z）
HORN_Z=3.5              # ホーンの溝の底（z）。上に開く
HORN_MID=4.0            # ホーンの溝の中央の半分の幅（y）
HORN_END=15.5           # 溝の両端の丸の中心（x、中心から）
HORN_END_R=2.0          # 溝の両端の丸の半径
HUB_R=4.0               # ホーンの軸の穴の半径（溝の形の中だけ、下のくぼみまで抜ける）
HOLES=[(0.0,15.0),(0.0,-15.0)]  # 上の穴の中心（中心からの x,y）
HOLE_R=2.5              # 上の穴の半径（深さは溝の底まで）
def horn(z0,z1):
    """ホーンの溝の形：中央の幅 2×HORN_MID から両端の丸へ細くなる"""
    x,y=C; e=HORN_END; m=HORN_MID; r=HORN_END_R
    poly=prism('z',[(x,y+m),(x+e,y+r),(x+e,y-r),(x,y-m),(x-e,y-r),(x-e,y+r)],z0,z1)
    return fuse(poly,cyl('z',(x+e,y),r,z0,z1),cyl('z',(x-e,y),r,z0,z1))
def base_disc(hole_r=HOLE_R,holes=HOLES,chamfer=0.0):
    s=cut(cyl('z',C,R,0,H),cyl('z',C,RECESS_R,0,RECESS_Z),horn(HORN_Z,H),common(cyl('z',C,HUB_R,RECESS_Z,HORN_Z),horn(RECESS_Z,HORN_Z)))
    return cut(s,*[hole('z',(C[0]+u,C[1]+v),H,-1,hole_r,H-HORN_Z,chamfer) for u,v in holes])
def make():
    return base_disc()
PRINT_DOWN='+z'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/sg90_2.step',f'{out}/sg90_2.stl')
