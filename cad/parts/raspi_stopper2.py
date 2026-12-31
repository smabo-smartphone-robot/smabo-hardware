"""raspi_stopper2：Raspberry Pi の角を押さえる L 字の部品。-x の面のピンで板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-3.5,6.5)            # 外形（x）
Y=(-7.5,7.5)            # 外形（y）
H=7.0                   # 高さ（z）
INNER=(3.5,-0.5)        # L の内側の角（x,y）：この x より -x、この y より -y を除く
PIN_C=(3.5,3.5)         # ピンの中心（y,z）
def make():
    s=prism('z',[(X[0],INNER[1]),(INNER[0],INNER[1]),(INNER[0],Y[0]),(X[1],Y[0]),(X[1],Y[1]),(X[0],Y[1])],0,H)
    return fuse(s,pin('x',PIN_C,X[0],-1))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/raspi_stopper2.step',f'{out}/raspi_stopper2.stl')
