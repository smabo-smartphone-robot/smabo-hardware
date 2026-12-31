"""cover_magsage：MagSafe の充電器を取り付けるカバー（100 mm 四方）。
上の面に充電器をのせる丸い台があり、下の面のかぎ（半分の輪）で充電器の縁を押さえる。ケーブルは、手前の溝から通す。
上の面の4本のピン（先を面取りし、根元を丸めたもの）で箱の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
SIZE=100.0              # 一辺
T=10.0                  # 厚さ（z）
WALL=10.0               # まわりの枠の幅
FLOOR=1.5               # 底の厚さ（z）。枠の内側は、ここから上が空く
C=(50.0,50.0)           # 丸い台とかぎの中心（x,y）
POST=(15.0,8.5)         # 台を支える柱：半径、上の面（z）
TABLE_R=27.5            # 台の半径。上の面は枠と同じ高さ
HOOK=(30.0,28.0,24.5)   # 下のかぎ：外の半径、壁の内の半径、先の内の半径
HOOK_Z=(-5.0,-4.5)      # かぎの下の面と、先の上の面（z）
HOOK_Y=50.0             # かぎは、この y より手前（-y の側）の半分だけ
SLOT=(45.0,55.0,26.0)   # ケーブルの溝：x の範囲と、奥の端（y）。枠の内側から、かぎの下まで
PINS=[(6.0,50.0),(50.0,6.0),(50.0,94.0),(94.0,50.0)]  # 上の面のピンの中心（x,y）
def make():
    s=cut(box(0,0,0,SIZE,SIZE,T),box(WALL,WALL,FLOOR,SIZE-WALL,SIZE-WALL,T))
    s=fuse(s,cyl('z',C,POST[0],FLOOR,POST[1]),cyl('z',C,TABLE_R,POST[1],T))
    hook=cut(cyl('z',C,HOOK[0],HOOK_Z[0],0),cyl('z',C,HOOK[1],HOOK_Z[1],0),cyl('z',C,HOOK[2],HOOK_Z[0],HOOK_Z[1]))
    s=fuse(s,common(hook,box(0,0,HOOK_Z[0],SIZE,HOOK_Y,0)))
    s=cut(s,box(SLOT[0],WALL,HOOK_Z[0],SLOT[1],SLOT[2],FLOOR))
    s=clean(fuse(s,*[pin16('z',c,T,+1,tip='chamfer') for c in PINS]))
    for c in PINS: s=root_fillet(s,'z',c,T)
    return s
PRINT_DOWN='-y'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/cover_magsage.step',f'{out}/cover_magsage.stl')
