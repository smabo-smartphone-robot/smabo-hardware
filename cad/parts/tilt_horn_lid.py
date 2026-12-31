"""tilt_horn_lid：チルトのサーボのホーンを押さえる蓋。3本のピンで tilt_post にはめる。
向きは印刷の向き（板の外の面が y=5.5、ピンが -y）。内の面には、ホーンの形のくぼみがある。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
Y_IN,Y_OUT=3.0,5.5        # 板の内と外の面（y）
W,H=63.33,9.0             # 板の幅（x）と高さ（z）
TABS=[(4.83,13.83),(49.83,58.83)]  # ピンをつける耳（x）
TAB_H=16.3                # 耳の上の端（z）
NOTCH_X,NOTCH_Z=(24.53,38.33),6.3  # 真ん中の切り欠き（x と下の端の z）
BAR_X=(2.13,60.53)        # ホーンを両側から押さえる棒（x）
BAR_Y0=0.2                # 棒の内の端（y）
BAR_Z=(1.49,5.51)         # 棒（z）
HORN_X=31.33              # ホーンの中心（x）
HORN_Y=Y_IN+0.94-6.7175   # ホーンの中心（y）。くぼみの深さは 0.94
HORN_C_R,HORN_END_R,HORN_END=6.7175,4.25,25.25   # ホーンの形（pan_plate_top と同じ値）
END_X,END_Z=72.33,8.9     # +x の端に足す耳（x の端と z の上の端）
PINS=[(9.33,12.55),(54.33,12.55),(67.83,4.45)] # ピン（x,z）
PIN_R,PIN_L=2.5,8.0       # ピンの半径と長さ
def make():
    out=[(0,0),(W,0),(W,H),(TABS[1][1],H),(TABS[1][1],TAB_H),(TABS[1][0],TAB_H),(TABS[1][0],H),
         (NOTCH_X[1],H),(NOTCH_X[1],NOTCH_Z),(NOTCH_X[0],NOTCH_Z),(NOTCH_X[0],H),
         (TABS[0][1],H),(TABS[0][1],TAB_H),(TABS[0][0],TAB_H),(TABS[0][0],H),(0,H)]
    s=fuse(prism('y',out,Y_IN,Y_OUT),box(BAR_X[0],BAR_Y0,BAR_Z[0],BAR_X[1],Y_IN,BAR_Z[1]),box(W-0.5,Y_IN,0,END_X,Y_OUT,END_Z))
    c=(HORN_X,HORN_Y)
    horn=fuse(hull2('z',c,HORN_C_R,(HORN_X-HORN_END,HORN_Y),HORN_END_R,-1,H+1),hull2('z',c,HORN_C_R,(HORN_X+HORN_END,HORN_Y),HORN_END_R,-1,H+1))
    s=clean(cut(s,horn))
    s=clean(fuse(s,*[cyl('y',p,PIN_R,Y_IN-PIN_L,Y_IN) for p in PINS]))
    return s
if __name__=='__main__':
    o=sys.argv[1] if len(sys.argv)>1 else '.'
    s=save(make(),f'{o}/tilt_horn_lid.step',f'{o}/tilt_horn_lid.stl'); print('tilt_horn_lid volume %.1f'%volume(s))
