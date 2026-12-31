"""bread_board_stopper：ブレッドボードを押さえる L 字の部品。-y の面のピンで板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-4.25,4.25)          # 外形（x）
Y=(-4.25,7.25)          # 外形（y）
H=5.5                   # 高さ（z）
INNER=(-1.25,5.25)      # L の内側の角（x,y）：この x より -x、この y より -y を除く
PIN_C=(1.5,2.75)        # ピンの中心（x,z）
def make():
    s=prism('z',[(X[0],INNER[1]),(INNER[0],INNER[1]),(INNER[0],Y[0]),(X[1],Y[0]),(X[1],Y[1]),(X[0],Y[1])],0,H)
    return fuse(s,pin('y',PIN_C,Y[0],-1))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/bread_board_stopper.step',f'{out}/bread_board_stopper.stl')
