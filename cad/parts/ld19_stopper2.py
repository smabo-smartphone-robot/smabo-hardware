"""ld19_stopper2：LD19 を押さえる部品。くぼみに LD19 の縁が入り、-y の面のピンで板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=11.0                  # 外形の半分（x）
Y=(-2.5,5.5)            # 外形（y）
H=13.5                  # 高さ（z）
POCKET_X=9.0            # くぼみの半分の幅（x）
POCKET_Y=3.5            # くぼみの奥の壁（y）。-y と上に開く
POCKET_Z=5.0            # くぼみの底（z）
PIN_C=(0.0,2.5)         # ピンの中心（x,z）
def make():
    s=cut(box(-X,Y[0],0,X,Y[1],H),box(-POCKET_X,Y[0],POCKET_Z,POCKET_X,POCKET_Y,H))
    return fuse(s,pin('y',PIN_C,Y[0],-1))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/ld19_stopper2.step',f'{out}/ld19_stopper2.stl')
