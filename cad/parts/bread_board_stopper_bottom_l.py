"""bread_board_stopper_bottom_l：ブレッドボードの下の角を押さえる部品（左）。-y の面のピンで板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-7.5,7.5)            # 外形（x）
Y=(-4.25,7.25)          # 外形（y）
LOW,TOP=5.0,10.0        # 低い段と高い段の上の面（z）
STEP_X=2.5              # 高い段の +x の端
POCKET=(-0.5,5.25,2.0)  # ボードの角が入るくぼみ：-x の壁（x）、+y の壁（y）、底（z）。+x・-y・上に開く
PIN_C=(-5.0,2.5)        # ピンの中心（x,z）
def make():
    s=fuse(box(X[0],Y[0],0,X[1],Y[1],LOW),box(X[0],Y[0],LOW,STEP_X,Y[1],TOP))
    s=cut(s,box(POCKET[0],Y[0],POCKET[2],X[1],POCKET[1],TOP))
    return fuse(s,pin('y',PIN_C,Y[0],-1))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/bread_board_stopper_bottom_l.step',f'{out}/bread_board_stopper_bottom_l.stl')
