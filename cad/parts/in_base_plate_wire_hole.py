"""in_base_plate_wire_hole：箱の穴に入れる板で、線を通す2つの穴がある。両端の縁で箱の溝にはまる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X,Y=40.0,39.75          # 板の半分の大きさ（x,y）
T=2.0                   # 板の厚さ
HOLE_X=(23.0,33.0)      # 線を通す穴（x）
HOLE_Y=(31.75,36.75)    # 線を通す穴（y、+y と -y の両方）
RAIL_W=2.0              # 両端の縁の幅（x）
RAIL_Y=36.75            # 縁の長さの半分（y）
RAIL_TOP=5.0            # 縁の上の面（z）
def make():
    s=box(-X,-Y,0,X,Y,T)
    s=cut(s,*[box(HOLE_X[0],sg*HOLE_Y[0],0,HOLE_X[1],sg*HOLE_Y[1],T) for sg in (1,-1)])
    return fuse(s,box(-X,-RAIL_Y,T,-X+RAIL_W,RAIL_Y,RAIL_TOP),box(X-RAIL_W,-RAIL_Y,T,X,RAIL_Y,RAIL_TOP))
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/in_base_plate_wire_hole.step',f'{out}/in_base_plate_wire_hole.stl')
