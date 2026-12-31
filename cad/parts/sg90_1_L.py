"""sg90_1_L：アームの根元の部品（左）。立てた板と、手前の台に SG90 が入る切り欠きがある。
+y の面の2本のピン（先と根元を丸めたもの）と、-y の面の2つの穴で相手の部品とつなぐ。sg90_1_R は、これを x で裏返し、穴の高さを変えた形。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=50.0                  # 板の外形の半分（x）
PLATE_Y=(-7.5,-2.5)     # 立てた板（y）
H=50.0                  # 板の高さ（z）
GROOVE=(-14.5,-4.0,5.0) # 板の +y の面の下の溝：+x の端（x）、底（y）、上の面（z）。-x の端まで
BLOCK=(-14.3,24.6,7.5,9.55)     # 手前の台：x の範囲、+y の面、上の面（z）
SERVO_Z=6.55            # サーボの切り欠きの天井（z）。下に開き、板も通る
# サーボの切り欠き（x,y）：本体と、左右の耳
SERVO=[(-6.6,-7.5),(16.9,-7.5),(16.9,0.0),(21.6,0.0),(21.6,2.9),(16.9,2.9),(16.9,7.5),(-6.6,7.5),(-6.6,2.9),(-11.3,2.9),(-11.3,0.0),(-6.6,0.0)]
PINS=[(-32.0,32.0),(32.0,32.0)]     # +y の面のピンの中心（x,z）
HOLES=[(-22.5,35.0),(-44.5,35.0)]   # -y の面から掘る穴の中心（x,z）
HOLE_R,HOLE_D=2.5,3.5
def make(holes=HOLES):
    s=fuse(box(-X,PLATE_Y[0],0,X,PLATE_Y[1],H),box(BLOCK[0],PLATE_Y[1],0,BLOCK[1],BLOCK[2],BLOCK[3]))
    s=cut(s,box(-X,GROOVE[1],0,GROOVE[0],PLATE_Y[1],GROOVE[2]),prism('z',SERVO,0,SERVO_Z))
    s=cut(s,*[cyl('y',c,HOLE_R,PLATE_Y[0],PLATE_Y[0]+HOLE_D) for c in holes])
    s=clean(fuse(s,*[pin16('y',c,PLATE_Y[1],+1) for c in PINS]))
    for c in PINS: s=root_fillet(s,'y',c,PLATE_Y[1])
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/sg90_1_L.step',f'{out}/sg90_1_L.stl')
