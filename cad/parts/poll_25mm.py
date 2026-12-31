"""poll_25mm：長さ 25 mm の丸い柱。両端のピンで板の穴にはめ、板と板の間をあける。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
L=25.0                  # 柱の長さ（ピンを除く）
R=3.5                   # 柱の半径
PIN_L=3.0               # 両端のピンの長さ
def make():
    return fuse(cyl('z',(0,0),R,PIN_L,PIN_L+L),pin('z',(0,0),PIN_L,-1),pin('z',(0,0),PIN_L+L,+1))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/poll_25mm.step',f'{out}/poll_25mm.stl')
