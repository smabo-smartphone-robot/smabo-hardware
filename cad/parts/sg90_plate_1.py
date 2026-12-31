"""sg90_plate_1：ハンドの SG90 を支える板。立てた薄い板と、手前の台に SG90 が入る切り欠きがある。
+y の面の2本のピン（先と根元を丸めたもの）で相手の部品とつなぐ。sg90_plate_2 は、これを x で裏返した形。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=50.0                  # 板の外形の半分（x）
PLATE_Y=(-6.0,-4.0)     # 立てた板（y）
H=50.0                  # 板の高さ（z）
BLOCK=(-24.6,14.3,6.0,9.55)     # 手前の台：x の範囲、+y の面、上の面（z）
SERVO_Z=6.55            # サーボの切り欠きの天井（z）。下に開き、板も通る
# サーボの切り欠き（x,y）：本体と、左右の耳
SERVO=[(-16.9,-6.0),(6.6,-6.0),(6.6,1.5),(11.3,1.5),(11.3,4.4),(6.6,4.4),(6.6,6.0),(-16.9,6.0),(-16.9,4.4),(-21.6,4.4),(-21.6,1.5),(-16.9,1.5)]
PINS=[(-32.0,32.0),(32.0,32.0)]     # +y の面のピンの中心（x,z）
def make():
    s=fuse(box(-X,PLATE_Y[0],0,X,PLATE_Y[1],H),box(BLOCK[0],PLATE_Y[1],0,BLOCK[1],BLOCK[2],BLOCK[3]))
    s=cut(s,prism('z',SERVO,0,SERVO_Z))
    s=clean(fuse(s,*[pin16('y',c,PLATE_Y[1],+1) for c in PINS]))
    for c in PINS: s=root_fillet(s,'y',c,PLATE_Y[1])
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/sg90_plate_1.step',f'{out}/sg90_plate_1.stl')
