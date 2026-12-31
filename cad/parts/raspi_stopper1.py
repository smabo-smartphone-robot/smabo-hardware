"""raspi_stopper1：Raspberry Pi の角を押さえる L 字の部品。-x の面のピンで板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-3.5,6.5)            # 外形（x）
Y=(-6.75,6.75)          # 外形（y）
H=6.0                   # 高さ（z）
INNER=(1.5,-0.75)       # L の内側の角（x,y）：この x より -x、この y より -y を除く
STEP=(3.5,-2.25,2.0)    # 基板の角が載る段：+x の壁（x）、+y の壁（y）、底（z）
PIN_C=(3.01919,3.0)     # ピンの中心（y,z）
def make():
    s=prism('z',[(X[0],INNER[1]),(INNER[0],INNER[1]),(INNER[0],Y[0]),(X[1],Y[0]),(X[1],Y[1]),(X[0],Y[1])],0,H)
    s=cut(s,box(INNER[0],Y[0],STEP[2],STEP[0],STEP[1],H))
    return fuse(s,pin('x',PIN_C,X[0],-1))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/raspi_stopper1.step',f'{out}/raspi_stopper1.stl')
