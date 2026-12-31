"""mobile_battery_cover_length_plus_7.5mm：mobile_battery_cover_template を下へ長くしたカバー。下の面だけがちがう（窓を分ける棒も、いっしょに下がる）。"""
import sys,os,runpy; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
_cover=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mobile_battery_cover_template.py'))['make']
BOTTOM=-7.5               # 下の面（z）
def make():
    return _cover(BOTTOM)
PRINT_DOWN='+x'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/mobile_battery_cover_length_plus_7.5mm.step',f'{out}/mobile_battery_cover_length_plus_7.5mm.stl')
