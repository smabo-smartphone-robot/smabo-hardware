"""DG01D-E_stopper2_LR：左右のモーターを上から押さえる部品。左右の受けのくぼみにモーターが入り、中央の板で左右をつなぐ。
-y の面の4本のピンで板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X_IN,X_OUT=28.75,50.25  # 左右の受けの内側と外側の面（x、左右対称）
Y=(-12.5,15.5)          # 受け（y）
H=10.0                  # 高さ（z）
BAR_Y=-6.5              # 中央の板の +y の面（-y の面は受けと同じ）
POCKET_X=(29.25,49.75)  # 上のくぼみ（x）
POCKET_Y=(-6.5,13.0)    # 上のくぼみ（y）
NOTCH=(29.75,-10.0)     # くぼみの -y の側の広がり：この x から外側、この y まで
POCKET_Z=6.0            # くぼみの底（z）。上に開く
HOLE_X=(37.25,41.25)    # くぼみの底の下の穴（x）
HOLE_Y=(-1.5,4.5)       # 穴（y）
HOLE_Z=1.0              # 穴の底（z）
PINS=[(-45.75,5.0),(-38.75,5.0),(39.25,5.0),(46.25,5.0)]   # ピンの中心（x,z）
def make():
    s=prism('z',[(-X_OUT,Y[0]),(X_OUT,Y[0]),(X_OUT,Y[1]),(X_IN,Y[1]),(X_IN,BAR_Y),(-X_IN,BAR_Y),(-X_IN,Y[1]),(-X_OUT,Y[1])],0,H)
    for sg in (-1,1):
        pts=[(POCKET_X[1],NOTCH[1]),(NOTCH[0],NOTCH[1]),(NOTCH[0],POCKET_Y[0]),(POCKET_X[0],POCKET_Y[0]),(POCKET_X[0],POCKET_Y[1]),(POCKET_X[1],POCKET_Y[1])]
        s=cut(s,prism('z',[(sg*x,y) for x,y in pts],POCKET_Z,H),box(sg*HOLE_X[0],HOLE_Y[0],HOLE_Z,sg*HOLE_X[1],HOLE_Y[1],POCKET_Z))
    return fuse(s,*[pin('y',c,Y[0],-1) for c in PINS])
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/DG01D-E_stopper2_LR.step',f'{out}/DG01D-E_stopper2_LR.stl')
