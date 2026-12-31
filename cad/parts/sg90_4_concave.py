"""sg90_4_concave：アームの関節の部品（凹）。下は門の形の脚で、上の板に SG90 が入るくぼみがある。
-y の面の5本のピンで相手の部品とつなぎ、左右の脚に丸い切り欠き、+x の側に半円の出っ張りがある。"""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
Y=(-2.775,5.775)        # 厚さ（y）
TOP=84.0                # 上の板の上の面（z）
# 外形（x,z）：左右の脚と足、梁、上の板
FRAME=[(-26.0,0.0),(-16.0,0.0),(-16.0,39.0),(16.0,39.0),(16.0,0.0),(26.0,0.0),(26.0,10.0),(20.5,10.0),(20.5,44.0),
       (17.0,44.0),(17.0,TOP),(-10.5,TOP),(-10.5,44.0),(-21.0,44.0),(-21.0,10.0),(-26.0,10.0)]
SERVO_Y=3.775           # サーボのくぼみの底（y）。-y の面から掘る
# サーボのくぼみ（x,z の多角形）：本体と、上下の耳が入る切り欠き。左上の角は残す
SERVO=[(14.0,52.25),(-3.55,52.25),(-3.55,47.55),(-6.45,47.55),(-6.45,52.25),(-10.5,52.25),(-10.5,75.75),
       (-6.45,75.75),(-6.45,80.45),(-3.55,80.45),(-3.55,75.75),(4.0,75.75),(4.0,TOP),(14.0,TOP)]
PINS=[(-21.0,5.0),(21.0,5.0),(0.0,47.8),(12.0,47.8),(-0.05,80.2)]  # -y の面のピンの中心（x,z）
CUT_Z=17.0              # 脚の丸い切り欠きの中心（z）。中心は -y の面の上
R_CUT=(16.0,19.0,5.25)  # 右の脚：x の範囲、半径
L_CUT_X=(-21.0,-16.0)   # 左の脚の丸い切り欠き（x）
L_CUT_R=4.0
L_SLOT_X=-17.5          # 左の脚で、上へ伸びる溝がある x（-x の端からここまで）
L_SLOT_TOP=(32.5,2.0)   # 溝の上の端の丸（中心の z、半径）
L_SLOT_LOW=1.0154       # 溝の斜めの辺の下の端：丸の中心からこの高さ（z）で丸と交わる点
TAB=(17.0,19.0,68.5,5.0)    # +x の半円の出っ張り：x の範囲、中心（z）、半径。-y の面から +y の側の半円
def make():
    y0=Y[0]
    s=prism('y',FRAME,y0,Y[1])
    s=cut(s,prism('y',SERVO,y0,SERVO_Y))
    s=cut(s,cyl('x',(y0,CUT_Z),R_CUT[2],R_CUT[0],R_CUT[1]),cyl('x',(y0,CUT_Z),L_CUT_R,*L_CUT_X))
    p0=(y0+math.sqrt(L_CUT_R**2-L_SLOT_LOW**2),CUT_Z+L_SLOT_LOW); p1=(y0+L_SLOT_TOP[1],L_SLOT_TOP[0])
    slot=fuse(prism('x',[(y0,CUT_Z),p0,p1,(y0,L_SLOT_TOP[0])],L_CUT_X[0],L_SLOT_X),cyl('x',(y0,L_SLOT_TOP[0]),L_SLOT_TOP[1],L_CUT_X[0],L_SLOT_X))
    s=cut(s,slot)
    x0,x1,zc,r=TAB
    s=fuse(s,common(cyl('x',(y0,zc),r,x0,x1),box(x0,y0,zc-r,x1,y0+r,zc+r)))
    return fuse(s,*[pin('y',c,y0,-1) for c in PINS])
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/sg90_4_concave.step',f'{out}/sg90_4_concave.stl')
