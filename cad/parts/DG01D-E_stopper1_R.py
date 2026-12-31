"""DG01D-E_stopper1_R：DG01D-E のモーターを横から押さえる部品（右）。DG01D-E_stopper1_L を y で裏返した形。"""
import sys,os,runpy; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
_left=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),'DG01D-E_stopper1_L.py'))['make']
def make():
    return mirror(_left(),'y')
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/DG01D-E_stopper1_R.step',f'{out}/DG01D-E_stopper1_R.stl')
