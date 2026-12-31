"""mobile_battery_case_partition：電池の箱の仕切り板。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
T=2.0           # 厚さ（x）
W=79.5          # 幅（y）
H=39.5          # 高さ（z）
def make():
    return box(0,0,0,T,W,H)
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/mobile_battery_case_partition.step',f'{out}/mobile_battery_case_partition.stl')
