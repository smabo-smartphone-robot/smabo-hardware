"""pca9685_stopper_r_top：PCA9685 の右上を押さえる L 字の部品。-x の面のピンで板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-4.25,7.25)          # 外形（x）
Y=(-6.5,6.5)            # 外形（y）
H=6.5                   # 高さ（z）
INNER=(2.25,-0.5)       # L の内側の角（x,y）：この x より -x、この y より +y を除く
SLOT_X=(3.75,6.25)      # 基板の角が入る溝（x）
SLOT_Y=2.5              # 溝の -y の壁（ここから +y の端まで）
SLOT_Z=4.0              # 溝の高さ（下から）
PIN_C=(-3.5,3.5)        # ピンの中心（y,z）
def make():
    s=prism('z',[(X[0],Y[0]),(X[1],Y[0]),(X[1],Y[1]),(INNER[0],Y[1]),(INNER[0],INNER[1]),(X[0],INNER[1])],0,H)
    s=cut(s,box(SLOT_X[0],SLOT_Y,0,SLOT_X[1],Y[1],SLOT_Z))
    return fuse(s,pin('x',PIN_C,X[0],-1))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/pca9685_stopper_r_top.step',f'{out}/pca9685_stopper_r_top.stl')
