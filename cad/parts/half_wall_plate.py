"""half_wall_plate：wall_plate を上下に半分にした板。base の面に2枚並べてつける（padding_plate の1枚の代わり）。
上の板は、同じ部品を180度回してつける。形は下の板の向き（板が x=4..6、ピンが -x の側）で作る。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from padding_plate import W,X0,PINS
T=2.0                     # 板の厚さ（1 mm と 2 mm を印刷して比べ、2 mm にした）
def make():
    pins=[p for p in PINS if p[1]<W/2]                 # 下半分の2本（元の部品と同じ位置）
    s=fuse(box(X0,-W/2,0,X0+T,W/2,W/2),*[pin16('x',p,X0,-1) for p in pins])
    for p in pins: s=root_fillet(s,'x',p,X0)
    return s
PRINT_DOWN='+x'   # 印刷の向き：外側の面をベッドに置き、ピンが上を向く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'
    s=save(print_pose(make(),PRINT_DOWN),f'{out}/half_wall_plate.step',f'{out}/half_wall_plate.stl'); print('half_wall_plate volume %.1f'%volume(s))
