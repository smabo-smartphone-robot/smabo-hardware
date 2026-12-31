"""sg90_plate_2：ハンドの SG90 を支える板。sg90_plate_1 を x で裏返した形。"""
import sys,os,runpy; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
_plate1=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sg90_plate_1.py'))['make']
def make():
    return mirror(_plate1(),'x')
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/sg90_plate_2.step',f'{out}/sg90_plate_2.stl')
