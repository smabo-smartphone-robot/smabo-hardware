"""cover_back_template：背面のカバーの、もとの形。線を通す2つの窓があり、下の面の4本のピンで箱の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-5.0,95.0)           # 外形（x）
Y=(-17.5,82.5)          # 外形（y）
T=10.0                  # 厚さ（z）
WINDOWS_X=[(7.0,42.5),(47.5,83.0)]  # 線を通す窓（x）
WINDOW_Y=(-5.5,14.0)    # 窓（y）
PINS=[(45.0,-11.5),(1.0,32.5),(89.0,32.5),(45.0,76.5)]  # ピンの中心（x,y）
def make():
    s=cut(box(X[0],Y[0],0,X[1],Y[1],T),*[box(x0,WINDOW_Y[0],0,x1,WINDOW_Y[1],T) for x0,x1 in WINDOWS_X])
    return fuse(s,*[pin('z',c,0,-1) for c in PINS])
PRINT_DOWN='-x'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/cover_back_template.step',f'{out}/cover_back_template.stl')
