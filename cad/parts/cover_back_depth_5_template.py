"""cover_back_depth_5_template：背面のカバーの、もとの形で、下に 5 mm の深さのくぼみがある。
線を通す2つの窓があり、下の面の4本のピンで箱の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-5.0,95.0)           # 外形（x）
Y=(-17.5,82.5)          # 外形（y）
Z=(-5.0,10.0)           # 外形（z）
DEPTH_X=(7.0,83.0)      # 下のくぼみ（x）
DEPTH_Y=(-5.5,70.5)     # 下のくぼみ（y）
DEPTH_TOP=0.0           # くぼみの天井（z）。下に開く
WINDOWS_X=[(7.0,42.5),(47.5,83.0)]  # 線を通す窓（x）
WINDOW_Y=(-5.5,14.0)    # 窓（y）
PINS=[(45.0,-11.5),(1.0,32.5),(89.0,32.5),(45.0,76.5)]  # ピンの中心（x,y）
def make():
    s=cut(box(X[0],Y[0],Z[0],X[1],Y[1],Z[1]),box(DEPTH_X[0],DEPTH_Y[0],Z[0],DEPTH_X[1],DEPTH_Y[1],DEPTH_TOP),
          *[box(x0,WINDOW_Y[0],DEPTH_TOP,x1,WINDOW_Y[1],Z[1]) for x0,x1 in WINDOWS_X])
    return fuse(s,*[pin('z',c,Z[0],-1) for c in PINS])
PRINT_DOWN='-y'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/cover_back_depth_5_template.step',f'{out}/cover_back_depth_5_template.stl')
