"""raspi_top_plate：Raspberry Pi の上に載せる板。中央に大きな丸い穴があり、上と下に柱を差す丸い穴が4つずつある。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
SIZE=100.0              # 一辺
T=5.0                   # 厚さ（z）
CENTER_R=30.0           # 中央の穴の半径
HOLE_R=2.5              # 柱を差す穴の半径
TOP_HOLES=[(18.0,18.0),(18.0,82.0),(82.0,18.0),(82.0,82.0)]   # 上から掘る穴（x,y）
TOP_DEPTH=3.5
BOTTOM_HOLES=[(10.0,10.0),(10.0,90.0),(90.0,10.0),(90.0,90.0)] # 下から掘る穴（x,y）
BOTTOM_DEPTH=3.5
def make():
    s=cut(box(0,0,0,SIZE,SIZE,T),cyl('z',(SIZE/2,SIZE/2),CENTER_R,0,T))
    s=cut(s,*[hole('z',c,T,-1,HOLE_R,TOP_DEPTH) for c in TOP_HOLES])
    return cut(s,*[hole('z',c,0,+1,HOLE_R,BOTTOM_DEPTH) for c in BOTTOM_HOLES])
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/raspi_top_plate.step',f'{out}/raspi_top_plate.stl')
