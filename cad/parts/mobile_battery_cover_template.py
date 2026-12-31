"""mobile_battery_cover_template：モバイルバッテリーの箱の上をふさぐカバー（100×60 mm、厚さ 10 mm）。
真ん中の棒で分けた2つの窓があり、上の面の4本のピン（先を面取りし、根元を丸めたもの）で箱の穴にはめる。
mobile_battery_cover_length_plus_* は、これを下へ長くしたもので、BOTTOM だけがちがう。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
SIZE=(100.0,60.0)       # 外形（x,y）
TOP=10.0                # 上の面（z）
BOTTOM=0.0              # 下の面（z）
WINDOW=(10.0,12.0,90.0,48.0)    # 窓（x0,y0,x1,y1）。上から下までぬける
BAR=(47.5,52.5)         # 窓を分ける棒（x）
BAR_H=10.0              # 窓を分ける棒の高さ。下の面から上へ
PINS=[(5.0,30.0),(50.0,5.0),(50.0,55.0),(95.0,30.0)]  # 上の面のピンの中心（x,y）
def make(bottom=BOTTOM):
    x0,y0,x1,y1=WINDOW
    s=cut(box(0,0,bottom,SIZE[0],SIZE[1],TOP),box(x0,y0,bottom,x1,y1,TOP))
    s=clean(fuse(s,box(BAR[0],y0,bottom,BAR[1],y1,bottom+BAR_H),*[pin16('z',c,TOP,+1,tip='chamfer') for c in PINS]))
    for c in PINS: s=root_fillet(s,'z',c,TOP)
    return s
PRINT_DOWN='+x'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/mobile_battery_cover_template.step',f'{out}/mobile_battery_cover_template.stl')
