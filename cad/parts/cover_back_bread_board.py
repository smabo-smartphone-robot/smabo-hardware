"""cover_back_bread_board：ブレッドボードを取り付ける背面のカバー（100 mm 四方、厚さ 10 mm）。
四角い窓（縁の幅 11 mm）に、ブレッドボードを留める縦の棒と2つの丸い台がある。+x の面に、ねじの穴がある。
-x の面の4本のピン（先と根元を丸めたもの）で箱の穴にはめる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
X=(-3.5,6.5)            # 厚さ（x）
Y=50.0                  # 外形の半分（y）
H=100.0                 # 高さ（z）
WINDOW=(39.0,11.0,89.0) # 四角い窓：y の半分、z の範囲。上から下までぬける
INNER_X=0.5             # 窓の中の棒と台の -x の面。+x の面は板と同じ
BAR=(16.0,23.0)         # 縦の棒（y）。窓の下から上まで
BOSSES=[(19.5,36.5),(35.5,36.5)]    # 丸い台の中心（y,z）
BOSS_R=5.5
HOLES=[(-44.0,5.5),(-44.0,27.5),(-46.0,36.5),(19.5,5.5),(46.0,37.0),(12.0,95.0),(46.0,77.0)]+BOSSES  # +x の面の穴の中心（y,z）
HOLE_R,HOLE_D=2.5,3.5
PINS=[(0.0,6.0),(0.0,94.0),(-44.0,50.0),(44.0,50.0)]   # -x の面のピンの中心（y,z）
def make():
    x0,x1=X
    s=cut(box(x0,-Y,0,x1,Y,H),box(x0,-WINDOW[0],WINDOW[1],x1,WINDOW[0],WINDOW[2]))
    s=fuse(s,box(INNER_X,BAR[0],WINDOW[1],x1,BAR[1],WINDOW[2]),*[cyl('x',c,BOSS_R,INNER_X,x1) for c in BOSSES])
    s=cut(s,*[cyl('x',c,HOLE_R,x1-HOLE_D,x1) for c in HOLES])
    s=clean(fuse(s,*[pin16('x',c,x0,-1) for c in PINS]))
    for c in PINS: s=root_fillet(s,'x',c,x0)
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(make(),f'{out}/cover_back_bread_board.step',f'{out}/cover_back_bread_board.stl')
