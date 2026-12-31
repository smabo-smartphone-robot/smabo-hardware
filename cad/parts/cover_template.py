"""cover_template：箱の面をふさぐカバーの、もとの形（100 mm 四方、厚さ 10 mm）。上の面の4本のピンで箱の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
SIZE=100.0              # 一辺
T=10.0                  # 厚さ（z）
PINS=[(6.0,50.0),(50.0,6.0),(50.0,94.0),(94.0,50.0)]  # ピンの中心（x,y）
def make():
    return fuse(box(0,0,0,SIZE,SIZE,T),*[pin('z',c,T,+1) for c in PINS])
PRINT_DOWN='+x'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/cover_template.step',f'{out}/cover_template.stl')
