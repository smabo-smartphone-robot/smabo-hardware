"""pan_stand_right：パンのサーボ（MG996R）を横から支える台の右側。
向きは印刷の向き（底の板が z=0、ピンのある前の壁が +y）。外形の箱から、中の空間とサーボの穴を引いて作る。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X0,X1=-50.0,50.0          # 外形（x）
Y0,Y1=-26.5,23.5          # 外形（y）。+y がピンのある前の壁
H=40.28                   # 高さ
FLOOR=2.98                # 底の板の厚さ
WALL=3.0                  # 外の壁の厚さ
BLOCK_X=(-28.0,37.998)    # サーボを抱える中の塊（x）
BLOCK_Y=8.5               # 中の塊の奥の面（y）
SERVO_X=(-10.502,30.498)  # サーボの胴の穴（x、幅 41.0）
SERVO_Y=13.5              # サーボの胴の穴の奥（y）
EAR_X=(-18.002,37.998)    # サーボの耳の溝（x、幅 56.0）
EAR_Z=(5.23,10.23)        # サーボの耳の溝（z）
BAR_Z=(28.73,33.23)       # 横に抜ける溝（z）
TOP_BAR_Z=38.23           # 胴の穴の上に残す梁の下の面
END_BAR_Y=13.5            # 左の端の空間に残す梁の奥（y）
PINS=[(-40.5,5.48),(-40.5,21.88),(39.5,21.88),(39.5,33.48)]    # はめ込み用のピン（x,z）
def make():
    s=box(X0,Y0,0,X1,Y1,H)
    xi0,xi1,yi0,yi1=X0+WALL,X1-WALL,Y0+WALL,Y1-WALL
    cuts=[
        box(xi0,yi0,FLOOR,xi1,BLOCK_Y,H),                      # 中の塊の奥の空間
        box(xi0,BLOCK_Y,FLOOR,BLOCK_X[0],END_BAR_Y,H),         # 左の端の空間（梁の奥）
        box(xi0,END_BAR_Y,FLOOR,BLOCK_X[0],yi1,BAR_Z[0]),      # 左の端の空間（梁より下）
        box(xi0,END_BAR_Y,BAR_Z[1],BLOCK_X[0],yi1,H),          # 左の端の空間（梁より上）
        box(BLOCK_X[1],BLOCK_Y,FLOOR,xi1,yi1,H),               # 右の端の空間
        box(X0,SERVO_Y,BAR_Z[0],SERVO_X[1],Y1,BAR_Z[1]),       # 横に抜ける溝
        box(SERVO_X[0],SERVO_Y,0,SERVO_X[1],Y1,EAR_Z[0]),      # サーボの胴の穴（耳より下）
        box(EAR_X[0],SERVO_Y,EAR_Z[0],EAR_X[1],Y1,EAR_Z[1]),   # サーボの耳の溝
        box(SERVO_X[0],SERVO_Y,EAR_Z[1],SERVO_X[1],Y1,BAR_Z[0]),
        box(SERVO_X[0],SERVO_Y,BAR_Z[1],SERVO_X[1],Y1,TOP_BAR_Z),
    ]
    s=clean(cut(s,*cuts))
    s=clean(fuse(s,*[pin16('y',p,Y1,+1) for p in PINS]))
    for p in PINS: s=root_fillet(s,'y',p,Y1)
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'
    s=save(make(),f'{out}/pan_stand_right.step',f'{out}/pan_stand_right.stl'); print('pan_stand_right volume %.1f'%volume(s))
