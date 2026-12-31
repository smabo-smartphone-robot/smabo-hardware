"""sg90_1_R：アームの根元の部品（右）。sg90_1_L を x で裏返した形で、-y の面の穴の高さだけがちがう。"""
import sys,os,runpy; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
_left=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sg90_1_L.py'))['make']
HOLES=[(22.5,28.5),(44.5,28.5)]     # -y の面から掘る穴の中心（x,z）。裏返したあとの位置
def make():
    return mirror(_left([(-x,z) for x,z in HOLES]),'x')
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/sg90_1_R.step',f'{out}/sg90_1_R.stl')
