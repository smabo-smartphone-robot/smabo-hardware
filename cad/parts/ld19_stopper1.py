"""ld19_stopper1：LD19 を両側から押さえる部品。左右の受けのくぼみに LD19 の縁が入り、下の細い板で左右をつなぐ。
-y の面の2本のピンで板の穴にはめる（左右でピンの高さが 0.2 mm ちがう）。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X_IN,X_OUT=19.5,32.4    # 左右の受けの内側と外側の面（x、左右対称）
Y=(-2.5,5.5)            # 受け（y）
H=23.8                  # 高さ（z）
POCKET_X=27.4           # くぼみの外側の壁（x）。中央の側と -y に開く
POCKET_Y=3.5            # くぼみの奥の壁（y）
POCKET_Z=(3.8,21.8)     # くぼみの底と天井（z）
BRIDGE_Y=0.0            # つなぐ板の +y の面（-y の面は受けと同じ）
BRIDGE_T=2.0            # つなぐ板の厚さ（z）
PINS=[(-29.9,12.8),(29.9,13.0)] # ピンの中心（x,z）
def make():
    parts=[]
    for sg in (-1,1):
        b=box(sg*X_IN,Y[0],0,sg*X_OUT,Y[1],H)
        parts.append(cut(b,box(sg*X_IN,Y[0],POCKET_Z[0],sg*POCKET_X,POCKET_Y,POCKET_Z[1])))
    s=fuse(box(-X_IN,Y[0],0,X_IN,BRIDGE_Y,BRIDGE_T),*parts)
    return fuse(s,*[pin('y',c,Y[0],-1) for c in PINS])
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/ld19_stopper1.step',f'{out}/ld19_stopper1.stl')
