"""mini_bread_board_stand：小さいブレッドボードを立てて支える板。2本の丸い腕の先のピンで、板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=25.5                  # 板の外形の半分（x）
Y=(2.75,7.75)           # 板（y）
H=35.0                  # 板の高さ（z）
HOOK_X=20.5             # +x の端の折り返し（ここから +x 側で y を伸ばす）
HOOK_Y=12.75            # 折り返しの +y の面
ARMS=[(-21.5,4.0),(18.5,4.0)]   # 丸い腕とピンの中心（x,z）
ARM_R=3.0               # 丸い腕の半径
ARM_END=-9.75           # 腕の先（y）。ピンはここから -y に出る
def make():
    s=prism('z',[(-X,Y[0]),(X,Y[0]),(X,HOOK_Y),(HOOK_X,HOOK_Y),(HOOK_X,Y[1]),(-X,Y[1])],0,H)
    return fuse(s,*[cyl('y',c,ARM_R,ARM_END,Y[0]) for c in ARMS],*[pin('y',c,ARM_END,-1) for c in ARMS])
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/mini_bread_board_stand.step',f'{out}/mini_bread_board_stand.stl')
