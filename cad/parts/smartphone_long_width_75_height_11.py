"""smartphone_long_width_75_height_11：スマホの長い辺を押さえる部品（幅 75 mm・厚さ 11 mm のスマホ用）。
先のとがった板と、スマホの角にかかる上下2本の腕とかぎでできている。-x の面の2本のピンで板の穴にはめる。
ほかの大きさのスマホに合わせるときは、板の長さと HOOK（厚さ）の数を変える。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
PLATE_X=(-7.0,-4.0)     # 板（x）
# 板の形（y,z）：+y の端がとがる
PLATE=[(-39.0,0.0),(24.0,0.0),(39.0,15.0),(24.0,30.0),(-39.0,30.0)]
ARM_Y=(-39.0,-36.0)     # 腕（y）
ARMS_Z=[(0.0,7.0),(23.0,30.0)]  # 上下の腕（z）
HOOK=(7.0,10.0,-33.0)   # かぎ：x の範囲、+y の端。高さは板と同じ
H=30.0
PINS=[(14.0,15.0),(24.0,15.0)]  # -x の面のピンの中心（y,z）
def make():
    s=prism('x',PLATE,*PLATE_X)
    s=fuse(s,*[box(PLATE_X[1],ARM_Y[0],z0,HOOK[0],ARM_Y[1],z1) for z0,z1 in ARMS_Z],box(HOOK[0],ARM_Y[0],0,HOOK[1],HOOK[2],H))
    s=clean(fuse(s,*[pin16('x',c,PLATE_X[0],-1) for c in PINS]))
    for c in PINS: s=root_fillet(s,'x',c,PLATE_X[0])
    return s
PRINT_DOWN='-y'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/smartphone_long_width_75_height_11.step',f'{out}/smartphone_long_width_75_height_11.stl')
