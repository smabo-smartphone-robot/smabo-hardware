"""tilt_holder_side：チルトの台の横の板。底の板に、I 形の柱と斜めの支えを立てる。
向きは印刷の向き（底の板が z=0）。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
PX,PY=39.85,39.8          # 底の板の半分の大きさ（x,y）
PZ=(0.005,2.005)          # 底の板の下と上の面（z）
WIN_X=(-7.0,7.1)          # 底の板の四角い穴（x）
WIN_Y=(-17.4,12.6)        # 底の板の四角い穴（y）
ROUND_C=(-22.0,-5.0)      # 底の板の丸い穴の中心（x,y）
ROUND_R=6.15              # 丸い穴の半径（直径 12.3）
TOP=63.0                  # 柱の上の端（z）
WEB_X=(15.85,20.0)        # 柱の真ん中の板（x）
WEB_Y=32.0                # 柱の真ん中の板の半分の長さ（y）
FL_X=(15.85,23.0)         # 柱の両端の板（x）
FL_Y=(32.0,34.0)          # 柱の両端の板（y、両側）
TOP_STEP_X=18.0           # 上の端の段（ここより -x は TOP-0.02）
GUS_Y=(31.0,34.0)         # 斜めの支え（y、両側）
GUS_X0=0.583              # 斜めの支えの根元（x、底の板の上の面で）
GUS_Z1=20.51              # 斜めの支えが柱につく高さ（z）
def make():
    s=box(-PX,-PY,PZ[0],PX,PY,PZ[1])
    s=cut(s,box(WIN_X[0],WIN_Y[0],PZ[0]-1,WIN_X[1],WIN_Y[1],PZ[1]+1),cyl('z',ROUND_C,ROUND_R,PZ[0]-1,PZ[1]+1))
    z0=PZ[1]
    parts=[box(WEB_X[0],-WEB_Y,z0,WEB_X[1],WEB_Y,TOP)]
    for sg in (-1,1):
        y0,y1=sorted((sg*FL_Y[0],sg*FL_Y[1])); parts.append(box(FL_X[0],y0,z0,FL_X[1],y1,TOP))
        g0,g1=sorted((sg*GUS_Y[0],sg*GUS_Y[1]))
        parts.append(prism('y',[(GUS_X0,z0),(WEB_X[0],z0),(WEB_X[0],GUS_Z1)],g0,g1))
    s=clean(fuse(s,*parts))
    s=clean(cut(s,box(WEB_X[0]-0.1,-PY,TOP-0.02,TOP_STEP_X,PY,TOP+1)))
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'
    s=save(make(),f'{out}/tilt_holder_side.step',f'{out}/tilt_holder_side.stl'); print('tilt_holder_side volume %.1f'%volume(s))
