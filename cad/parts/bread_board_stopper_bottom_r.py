"""bread_board_stopper_bottom_r：ブレッドボードの下の角を押さえる部品（右）。-x の面のピンで板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-4.25,7.25)          # 外形（x）
Y=(-7.5,7.5)            # 外形（y）
LOW,TOP=5.0,10.0        # 低い段と高い段の上の面（z）
STEP_Y=2.5              # 高い段の +y の端
POCKET=(5.25,-0.5,2.0)  # ボードの角が入るくぼみ：+x の壁（x）、-y の壁（y）、底（z）。-x・+y・上に開く
PIN_C=(-5.0,2.5)        # ピンの中心（y,z）
def make():
    s=fuse(box(X[0],Y[0],0,X[1],Y[1],LOW),box(X[0],Y[0],LOW,X[1],STEP_Y,TOP))
    s=cut(s,box(X[0],POCKET[1],POCKET[2],POCKET[0],Y[1],TOP))
    return fuse(s,pin('x',PIN_C,X[0],-1))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/bread_board_stopper_bottom_r.step',f'{out}/bread_board_stopper_bottom_r.stl')
