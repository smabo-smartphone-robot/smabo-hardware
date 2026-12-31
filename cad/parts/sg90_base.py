"""sg90_base：ハンドの根元の円板。sg90_2 と同じ円板とホーンの溝で、上の2つの穴の位置と大きさがちがい、入口を面取りする。"""
import sys,os,runpy; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
HOLES=[(0.0,10.0),(0.0,-10.0)]  # 上の穴の中心（円板の中心からの x,y）
HOLE_R=2.55             # 上の穴の半径（深さは溝の底まで）
CHAMFER=0.4             # 穴の入口の面取り
_disc=runpy.run_path(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'parts','sg90_2.py'))['base_disc']
def make():
    return _disc(HOLE_R,HOLES,CHAMFER)
PRINT_DOWN='+z'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/sg90_base.step',f'{out}/sg90_base.stl')
