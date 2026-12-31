"""tt_motor_stopper2_LR：左右の TT モーターを上から押さえる部品。左右の受けのくぼみにモーターが入り、
上のほうの板で左右をつなぐ。-y の面の4本のピンで板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X_IN,X_OUT=28.5,50.0    # 左右の受けの内側と外側の面（x、左右対称）
Y=(-12.25,15.25)        # 受け（y）
H=16.5                  # 高さ（z）
BAR_Y=-6.25             # つなぐ板の +y の面（-y の面は受けと同じ）
BAR_Z=7.45426           # つなぐ板の下の面（z）
BAR_T=9.0               # つなぐ板の厚さ（z）
POCKET_X=(29.5,49.0)    # 上のくぼみ（x）
POCKET_Y=(-8.25,14.25)  # 上のくぼみ（y）
POCKET_Z=8.0            # くぼみの底（z）。上に開く
HOLE_X=(37.0,41.5)      # くぼみの底の下の穴（x）
HOLE_Y=(-0.25,6.25)     # 穴（y）
HOLE_Z=2.5              # 穴の底（z）
PINS=[(sg*39.25,z) for sg in (-1,1) for z in (5.0,12.5)]   # ピンの中心（x,z）
def make():
    s=box(-X_IN,Y[0],BAR_Z,X_IN,BAR_Y,BAR_Z+BAR_T)
    for sg in (-1,1):
        b=box(sg*X_IN,Y[0],0,sg*X_OUT,Y[1],H)
        b=cut(b,box(sg*POCKET_X[0],POCKET_Y[0],POCKET_Z,sg*POCKET_X[1],POCKET_Y[1],H),box(sg*HOLE_X[0],HOLE_Y[0],HOLE_Z,sg*HOLE_X[1],HOLE_Y[1],POCKET_Z))
        s=fuse(s,b)
    return fuse(s,*[pin('y',c,Y[0],-1) for c in PINS])
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/tt_motor_stopper2_LR.step',f'{out}/tt_motor_stopper2_LR.stl')
