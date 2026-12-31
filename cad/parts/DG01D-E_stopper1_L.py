"""DG01D-E_stopper1_L：DG01D-E のモーターを横から押さえる部品（左）。上のくぼみにモーターの丸い端が入り、-y の面の2本のピンで板の穴にはめる。
DG01D-E_stopper1_R は、これを y で裏返した形。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=14.5                  # 外形の半分（x）
Y=(-12.5,15.5)          # 外形（y）
H=7.0                   # 高さ（z）
POCKET_X=13.5           # くぼみの半分の幅（x）
POCKET_Y=(-7.5,10.5)    # くぼみの四角い部分（y）。x はくぼみの -x の端から円の中心まで
ROUND_C=(4.0,1.5)       # くぼみの丸い部分の中心（x,y）
ROUND_R=10.0            # くぼみの丸い部分の半径
POCKET_Z=1.5            # くぼみの底（z）。上に開く
PINS=[(3.5,3.5),(10.5,3.5)]     # ピンの中心（x,z）
def make():
    s=box(-X,Y[0],0,X,Y[1],H)
    pocket=fuse(box(-POCKET_X,POCKET_Y[0],POCKET_Z,ROUND_C[0],POCKET_Y[1],H),cyl('z',ROUND_C,ROUND_R,POCKET_Z,H))
    s=cut(s,common(pocket,box(-POCKET_X,Y[0],POCKET_Z,POCKET_X,Y[1],H)))
    return fuse(s,*[pin('y',c,Y[0],-1) for c in PINS])
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/DG01D-E_stopper1_L.step',f'{out}/DG01D-E_stopper1_L.stl')
