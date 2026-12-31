"""pca9685_stopper_l：PCA9685 の左の縁を押さえる部品。上の溝に基板の縁が入り、-y の面の2本のピンで板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=15.0                  # 外形の半分（x）
Y=(-4.25,7.25)          # 外形（y）
H=12.0                  # 高さ（z）
SLOT_X=(-12.5,14.0)     # 基板の縁が入る溝（x）
SLOT_Y=(3.75,6.25)      # 溝（y）
SLOT_Z=6.5              # 溝の底（z）。上に開く
PINS=[(-11.0,6.0),(11.0,6.0)]   # ピンの中心（x,z）
def make():
    s=cut(box(-X,Y[0],0,X,Y[1],H),box(SLOT_X[0],SLOT_Y[0],SLOT_Z,SLOT_X[1],SLOT_Y[1],H))
    return fuse(s,*[pin('y',c,Y[0],-1) for c in PINS])
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/pca9685_stopper_l.step',f'{out}/pca9685_stopper_l.stl')
