"""pca9685_stopper_r_bottom：PCA9685 の右下を押さえる部品。+x の面のピンで板の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-7.25,4.25)          # 外形（x）
Y=3.7335                # 外形の半分（y）
H=7.0                   # 高さ（z）
SLOT_X=(-6.25,-3.75)    # 基板の角が入る溝（x）
SLOT_Y=-0.2665          # 溝の -y の壁（ここから +y の端まで）
SLOT_Z=4.0              # 溝の高さ（下から）
PIN_C=(1.2335,3.5)      # ピンの中心（y,z）
def make():
    s=cut(box(X[0],-Y,0,X[1],Y,H),box(SLOT_X[0],SLOT_Y,0,SLOT_X[1],Y,SLOT_Z))
    return fuse(s,pin('x',PIN_C,X[1],+1))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/pca9685_stopper_r_bottom.step',f'{out}/pca9685_stopper_r_bottom.stl')
