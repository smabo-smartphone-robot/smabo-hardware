"""base：頭の箱の側面の部品。同じ部品を4個つないで箱にする。
片方の端（-y）は丸い耳と直径4 mmの軸、もう片方の端（+y）は軸にはめる C の字のつめ。
上の面（z=10..12）には、箱の中の板を差す溝を作るためのリブがある。
向きは印刷の向き（外側の面が z=0）。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
Y0=0.17                    # 部品の中心（y）
L=80.0                     # 長さ（x）
HALF=39.9                  # 板の端までの距離（y、中心から）
T=10.0                     # 板の厚さ（z）
OPEN_X,OPEN_Y=33.0,31.0    # 中の窓の半分の大きさ（x、y）
BOSS_R=4.5                 # 窓の四隅に残す、ピンの穴のまわりの丸
CORNER=[(x,Y0+y) for x in (-32.0,32.0) for y in (-32.0,32.0)]   # 四隅のピンの穴の中心
PIN_HOLE_R,PIN_HOLE_D,CHAMFER=2.5,3.5,0.4   # ピン（直径5 mm）の穴：深さ3.5 mm、入口の面取り0.4 mm
SIDE_HOLE_Z=6.0            # 左右の端（x=±40）の穴の高さ
RIB_W,RIB_PITCH,RIB_H=2.0,4.3,2.0           # リブの幅・間隔・高さ（溝の幅は2.3 mm）
RIB_Y0,RIB_N=-36.5,18      # 最初のリブの中心（y、中心から）と本数
KNUCKLE_R,AXIS_Z,AXIS_Y=5.0,5.0,45.0        # 耳とつめの外の半径、軸の高さ、軸までの距離（y、中心から）
SHAFT_R=2.0                # 軸の半径（直径4 mm）
CLIP_R=2.15                # つめの穴の半径（軸とのすき間0.15 mm）
SLOT=(3.2,6.8)             # つめの入口の高さの範囲（幅3.6 mm）
KNUCKLES=[(-40.0,-30.1),(-19.9,-10.1),(0.1,9.9),(20.1,29.9)]   # -y の端の耳の x の範囲
CLIPS=[(-29.9,-20.1),(-9.9,-0.1),(10.1,19.9),(30.1,40.0)]      # +y の端のつめの x の範囲
def end_lobe(sign,x0,x1):
    """端の丸い形（板の端から軸の中心までの四角と、軸のまわりの円）"""
    yc=Y0+sign*AXIS_Y; ye=Y0+sign*HALF
    return fuse(box(x0,min(ye,yc),0,x1,max(ye,yc),T),cyl('x',(yc,AXIS_Z),KNUCKLE_R,x0,x1))
def make():
    s=box(-L/2,Y0-HALF,0,L/2,Y0+HALF,T)
    window=cut(box(-OPEN_X,Y0-OPEN_Y,-1,OPEN_X,Y0+OPEN_Y,T+RIB_H+1),*[cyl('z',c,BOSS_R,-2,T+RIB_H+2) for c in CORNER])
    ribs=[box(-L/2,Y0+RIB_Y0+RIB_PITCH*k-RIB_W/2,T,L/2,Y0+RIB_Y0+RIB_PITCH*k+RIB_W/2,T+RIB_H) for k in range(RIB_N)]
    s=fuse(s,*ribs)
    s=cut(s,window)
    s=fuse(s,*[end_lobe(-1,a,b) for a,b in KNUCKLES],cyl('x',(Y0-AXIS_Y,AXIS_Z),SHAFT_R,-L/2,L/2))
    yc=Y0+AXIS_Y
    clips=[cut(end_lobe(+1,a,b),cyl('x',(yc,AXIS_Z),CLIP_R,a-1,b+1),box(a-1,yc,SLOT[0],b+1,yc+KNUCKLE_R+1,SLOT[1])) for a,b in CLIPS]
    s=fuse(s,*clips)
    s=cut(s,*[hole('z',c,0.0,+1,PIN_HOLE_R,PIN_HOLE_D,CHAMFER) for c in CORNER])
    s=cut(s,hole('x',(Y0,SIDE_HOLE_Z),-L/2,+1,PIN_HOLE_R,PIN_HOLE_D,CHAMFER),hole('x',(Y0,SIDE_HOLE_Z),L/2,-1,PIN_HOLE_R,PIN_HOLE_D,CHAMFER))
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'
    s=save(make(),f'{out}/base.step',f'{out}/base.stl'); print('base volume %.1f'%volume(s))
