"""tilt_post：チルトのサーボを支える柱。円い板（ピンで tilt_holder_side 側にはめる）・梁・軸・柱・かぎ形の受けでできている。
向きは印刷の向き（円い板の平らな縁が z=0）。軸はすべて (y,z)=AX を通る x の向き。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
AX=(-15.24,32.0)          # 軸の中心（y,z）
# 円い板
DISC_C,DISC_R=(3.5,27.0),30.0     # 円の中心（x,z）と半径
DISC_Z=(0.0,54.0)                 # 上下の平らな縁（z）
DISC_Y=(15.76,21.25)              # 板の内と外の面（y）
PINS=[(x,z) for x in (-14.18,21.18) for z in (9.32,44.68)]   # 外の面のピン（x,z）
PIN_L=3.01
# 梁
BEAM_Z=(23.0,41.0)                # 梁（z）
BEAM_X=(-29.8,-10.9)              # 梁（x）
BEAM_NOTCH=(-27.0,-1.74)          # 梁の -x・+y の角の切り欠き（この x より -x、この y より +y）
BEAM_Y1=10.76                     # 梁の +y の端（ここから先は円い板の円で切る）
BEAM_STEP=(-14.7,-5.84)           # 梁の +x の側の -y の端（この x より +x では y がこの値まで）
BEAM_END_R,BEAM_END_X=9.0,-19.86  # 梁の -y の端の丸み（軸のまわり）と、その +x の端
# 軸
AXLE_R,AXLE_X0=6.0,-33.5          # 軸（直径 12.0）と -x の端
AXLE_HOLE=[(3.5,-34.0,-20.0),(3.6,-20.0,-18.86)]   # 軸の中の穴（半径, x0, x1）
# 柱
COL_X=(-21.92,-13.2); COL_Y=(-21.06,-6.66); COL_H=63.33
HORN_X=(-18.86,-14.54)            # ホーンが入る溝（x）
HORN_C=(-15.2175,32.0)            # ホーンの中心（y,z）
HORN_C_R,HORN_END_R,HORN_END=6.7175,4.25,25.25   # ホーンの形（pan_plate_top と同じ値）
HORN_FLAT=(-18.86,-15.0,-8.5,32.27,39.37)        # 溝の中の平らな逃げ（x0,x1, y の上の端, z0,z1）
HORN_TIP_Y,HORN_TIP_Z=-13.003,2.47              # 溝の両端の平らな天井（y）と、両端の底（z、上は COL_H との対称）
HORN_TIP_X0,HORN_TIP_T=-19.86,0.13              # 両端の底の段の -x の端と厚さ
NOTCH_X,NOTCH_R=(-15.2,-13.2),6.85               # 軸を逃がす U 字の切り欠き（x と半径）
# はめ込みの腕
ARM_X=(-29.5,-21.92); ARM_Y=(-21.04,-7.24); ARM_Z=[(4.5,13.5),(49.5,58.5)]
ARM_HOLES=[(-25.75,9.0),(-25.75,54.0)]; ARM_HOLE_R,ARM_HOLE_D=2.5,8.5
END_X,END_Z=(-22.1,-13.2),(-9.0,0.5)   # 柱の -z の端に足す台（x,z）。y は ARM_Y と同じ
END_HOLE=(-17.65,-4.5)                 # 台の穴（x,z）
# かぎ形の受け
HOOK_X=(29.7,33.9); HOOK_Y1=16.76; HOOK_Z=(25.0,39.0); HOOK_R=7.0; SLOT_R=4.4
HOOK_R2,HOOK_R2_Y=8.0,-21.44           # 受けの丸を広げる半径と、その -y の端
GUSSET=[(17.828,15.76),(29.85,4.76),(29.85,15.76)]; GUSSET_Z=(24.6,39.4)
def sweep_down(ax_x,c,r,z0,z1,x0,x1):
    """軸のまわりの円（中心 c=(y,z)、半径 r）を -y の側へ伸ばした形"""
    return fuse(cyl('x',c,r,x0,x1),box(x0,-60,c[1]-r,x1,c[0],c[1]+r))
def make():
    disc=common(cyl('y',DISC_C,DISC_R,DISC_Y[0]-20,DISC_Y[1]),box(-40,-40,DISC_Z[0],40,40,DISC_Z[1]))  # 円の柱（あとで y を切る）
    plate=common(disc,box(-40,DISC_Y[0],-1,40,DISC_Y[1],60))
    beam=fuse(box(BEAM_X[0],AX[0],BEAM_Z[0],BEAM_STEP[0],BEAM_Y1,BEAM_Z[1]),
              box(BEAM_STEP[0],BEAM_STEP[1],BEAM_Z[0],BEAM_X[1],BEAM_Y1,BEAM_Z[1]),
              common(box(BEAM_NOTCH[0],BEAM_Y1,BEAM_Z[0],BEAM_X[1],DISC_Y[0],BEAM_Z[1]),disc),
              cyl('x',AX,BEAM_END_R,BEAM_X[0],BEAM_END_X))
    beam=cut(beam,box(BEAM_X[0]-1,BEAM_NOTCH[1],BEAM_Z[0]-1,BEAM_NOTCH[0],BEAM_Y1+1,BEAM_Z[1]+1))
    col=box(COL_X[0],COL_Y[0],0,COL_X[1],COL_Y[1],COL_H)
    hc=(HORN_C[0],HORN_C[1]); a0,a1=HORN_X
    horn=fuse(hull2('x',hc,HORN_C_R,(HORN_C[0],HORN_C[1]-HORN_END),HORN_END_R,a0,a1),
              hull2('x',hc,HORN_C_R,(HORN_C[0],HORN_C[1]+HORN_END),HORN_END_R,a0,a1),
              box(a0,-60,HORN_C[1]-HORN_END-HORN_END_R,a1,HORN_C[0],HORN_C[1]+HORN_END+HORN_END_R),
              box(HORN_FLAT[0],-60,HORN_FLAT[3],HORN_FLAT[1],HORN_FLAT[2],HORN_FLAT[4]),
              *[box(x0,-60,z0,a1,HORN_TIP_Y,z1) for x0,(z0,z1) in
                [(a0,(HORN_TIP_Z,HORN_C[1]-HORN_END)),(a0,(HORN_C[1]+HORN_END,2*HORN_C[1]-HORN_TIP_Z)),
                 (HORN_TIP_X0,(HORN_TIP_Z,HORN_TIP_Z+HORN_TIP_T)),(HORN_TIP_X0,(2*HORN_C[1]-HORN_TIP_Z-HORN_TIP_T,2*HORN_C[1]-HORN_TIP_Z))]])
    notch=sweep_down('x',AX,NOTCH_R,0,0,NOTCH_X[0],NOTCH_X[1])
    arms=[box(ARM_X[0],ARM_Y[0],z0,ARM_X[1],ARM_Y[1],z1) for z0,z1 in ARM_Z]+[box(END_X[0],ARM_Y[0],END_Z[0],END_X[1],ARM_Y[1],END_Z[1])]
    axle=cyl('x',AX,AXLE_R,AXLE_X0,BEAM_X[0]+0.01)
    hook=fuse(box(HOOK_X[0],AX[0],HOOK_Z[0],HOOK_X[1],HOOK_Y1,HOOK_Z[1]),cyl('x',AX,HOOK_R,HOOK_X[0],HOOK_X[1]),
              common(cyl('x',AX,HOOK_R2,HOOK_X[0],HOOK_X[1]),box(HOOK_X[0],HOOK_R2_Y,AX[1]-HOOK_R2,HOOK_X[1],AX[0]+HOOK_R2,AX[1]+HOOK_R2)))
    hook=cut(hook,sweep_down('x',AX,SLOT_R,0,0,HOOK_X[0]-1,HOOK_X[1]+1))
    gus=prism('z',GUSSET,GUSSET_Z[0],GUSSET_Z[1])
    s=clean(fuse(plate,beam,col,axle,hook,gus,*arms))
    s=clean(cut(s,horn,notch,*[cyl('x',AX,r,x0,x1) for r,x0,x1 in AXLE_HOLE],
                *[cyl('y',h,ARM_HOLE_R,ARM_Y[0]-1,ARM_Y[0]+ARM_HOLE_D) for h in ARM_HOLES+[END_HOLE]]))
    s=clean(fuse(s,*[pin16('y',p,DISC_Y[1],+1,length=PIN_L) for p in PINS]))
    for p in PINS: s=root_fillet(s,'y',p,DISC_Y[1])
    return s
PRINT_DOWN='+z'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    o=sys.argv[1] if len(sys.argv)>1 else '.'
    s=save(print_pose(make(),PRINT_DOWN),f'{o}/tilt_post.step',f'{o}/tilt_post.stl'); print('tilt_post volume %.1f'%volume(s))
