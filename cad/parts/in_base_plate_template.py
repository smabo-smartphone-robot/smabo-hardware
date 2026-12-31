"""in_base_plate_template：箱の穴に入れる板の、もとの形（80 mm 四方、厚さ 2 mm の板）。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
SIZE=80.0       # 板の一辺
T=2.0           # 厚さ
def make():
    return box(0,0,0,SIZE,SIZE,T)
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/in_base_plate_template.step',f'{out}/in_base_plate_template.stl')
