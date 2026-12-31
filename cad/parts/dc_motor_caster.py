"""dc_motor_caster：台車の後ろを支えるキャスター代わりの塊。-x の面の2本のピンで箱の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-15.5,18.5)          # 外形（x）
Y=9.0                   # 外形の半分（y）
H=18.0                  # 高さ（z）
PINS=[(0.0,4.0),(0.0,14.0)]     # ピンの中心（y,z）
def make():
    return fuse(box(X[0],-Y,0,X[1],Y,H),*[pin('x',c,X[0],-1) for c in PINS])
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/dc_motor_caster.step',f'{out}/dc_motor_caster.stl')
