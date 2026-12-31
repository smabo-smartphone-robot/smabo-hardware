"""arm_hand：ハンドの手のひらの部品。丸い面（x=13.5）から、先がとがった形にふくらむ。
丸い面の2本のピン（先と根元を丸めたもの）でハンドの板につなぐ。
ふくらんだ面は自由な曲面で、寸法では表せない。そのため、曲面を決める点（B スプラインの制御点）を、そのまま書いている。
先の平らな丸（x=-16.5、半径 0.5）は、平らな面でとじる。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from cadlib import *
from OCP.Geom import Geom_BSplineSurface
from OCP.TColgp import TColgp_Array2OfPnt
from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing,BRepBuilderAPI_MakeSolid
from OCP.gp import gp_Pln
from OCP.TopAbs import TopAbs_SHELL
BASE_X=13.5             # 丸い面（x）。ピンはここから +x へ出る
TIP_X=-16.5             # 先の平らな丸（x）
PINS=[(0.0,21.716),(0.0,41.717)]    # ピンの中心（y,z）
# 曲面：u は丸い面のまわり（周期的、3 次）、v は丸い面から先へ（3 次）。行ごとに x と、(y,z) の制御点
U_KNOTS=[i/16 for i in range(17)]
U_MULTS=[3,1,1,1,2,1,1,1,2,1,1,1,2,1,1,1,3]
V_KNOTS=[0.0,0.988590166471,1.0]
V_MULTS=[4,2,4]
POLES=[
    (13.5,[(0,1.7165),(-3.926991,1.7165),(-11.778908,3.278763),(-21.768026,9.948644),(-28.437828,19.937594),(-30.00053,27.789654),(-30.000527,35.643399),(-28.437832,43.495425),(-21.767998,53.484502),(-11.778919,60.154333),(-3.926882,61.717026),(3.926882,61.717026),(11.778919,60.154333),(21.767998,53.484502),(28.437832,43.495425),(30.000527,35.643399),(30.00053,27.789654),(28.437828,19.937594),(21.768026,9.948644),(11.778908,3.278763),(3.926991,1.7165)]),
    (-6.385902,[(0,-2.947832),(-2.63981,-2.947832),(-8.54472,-1.699911),(-17.037049,3.767828),(-23.175447,12.03641),(-24.721912,18.537673),(-24.721908,25.009479),(-23.473556,31.510708),(-18.005863,39.779417),(-9.737153,45.247106),(-3.235912,46.495456),(3.235912,46.495456),(9.737153,45.247106),(18.005863,39.779417),(23.473556,31.510708),(24.721908,25.009479),(24.721912,18.537673),(23.175447,12.03641),(17.037049,3.767828),(8.54472,-1.699911),(2.63981,-2.947832)]),
    (-16.385902,[(0,1.885501),(-1.359538,1.885704),(-4.582872,2.768359),(-9.659812,6.156135),(-13.71046,11.011991),(-14.888024,14.824706),(-14.888024,18.722403),(-14.005125,22.535085),(-10.61747,27.391017),(-5.761532,30.778676),(-1.948858,31.661573),(1.948858,31.661573),(5.761532,30.778676),(10.61747,27.391017),(14.005125,22.535085),(14.888024,18.722403),(14.888024,14.824706),(13.71046,11.011991),(9.659812,6.156135),(4.582872,2.768359),(1.359538,1.885704)]),
    (-16.501317,[(0,16.381902),(-0.050508,16.381854),(-0.145704,16.398048),(-0.255468,16.471416),(-0.321211,16.583748),(-0.333956,16.672132),(-0.333956,16.759549),(-0.31781,16.847941),(-0.244416,16.960258),(-0.1321,17.033652),(-0.043707,17.049798),(0.043707,17.049798),(0.1321,17.033652),(0.244416,16.960258),(0.31781,16.847941),(0.333956,16.759549),(0.333956,16.672132),(0.321211,16.583748),(0.255468,16.471416),(0.145704,16.398048),(0.050508,16.381854)]),
    (-16.501317,[(0,16.548568),(-0.021817,16.548568),(-0.064542,16.558529),(-0.119089,16.596624),(-0.157273,16.65114),(-0.167273,16.693946),(-0.167273,16.737738),(-0.157312,16.780543),(-0.119218,16.835059),(-0.064701,16.873154),(-0.021896,16.883115),(0.021896,16.883115),(0.064701,16.873154),(0.119218,16.835059),(0.157312,16.780543),(0.167273,16.737738),(0.167273,16.693946),(0.157273,16.65114),(0.119089,16.596624),(0.064542,16.558529),(0.021817,16.548568)]),
    (-16.5,[(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165),(0,16.7165)]),
]
def _array(vals,cls):
    a=cls(1,len(vals))
    for i,v in enumerate(vals): a.SetValue(i+1,v)
    return a
def dome():
    """ふくらんだ面と、丸い面でとじた立体。"""
    nu,nv=len(POLES[0][1]),len(POLES)
    p=TColgp_Array2OfPnt(1,nu,1,nv)
    for j,(x,pts) in enumerate(POLES):
        for i,(y,z) in enumerate(pts): p.SetValue(i+1,j+1,gp_Pnt(x,y,z))
    srf=Geom_BSplineSurface(p,_array(U_KNOTS,TColStd_Array1OfReal),_array(V_KNOTS,TColStd_Array1OfReal),
        _array(U_MULTS,TColStd_Array1OfInteger),_array(V_MULTS,TColStd_Array1OfInteger),3,3,True,False)
    face=BRepBuilderAPI_MakeFace(srf,0.0,1.0,0.0,V_KNOTS[1],1e-7).Face()     # 先の平らな丸の手前まで
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeWire
    caps=[]
    for x in (BASE_X,TIP_X):
        rim=[e for e in edges_where(face,lambda px,py,pz:abs(px-x)<1e-3) if not BRep_Tool.Degenerated_s(e) and abs(_mid(e)[0]-x)<1e-3]
        caps.append(BRepBuilderAPI_MakeFace(gp_Pln(gp_Pnt(x,0,0),gp_Dir(1,0,0)),BRepBuilderAPI_MakeWire(rim[0]).Wire()).Face())
    sew=BRepBuilderAPI_Sewing(1e-6); sew.Add(face)
    for c in caps: sew.Add(c)
    sew.Perform()
    sh=TopoDS.Shell_s(next_shell(sew.SewedShape()))
    s=BRepBuilderAPI_MakeSolid(sh).Solid()
    if volume(s)<0: s=TopoDS.Solid_s(s.Reversed())
    return s
def _mid(e):
    from OCP.BRepAdaptor import BRepAdaptor_Curve
    c=BRepAdaptor_Curve(e); q=c.Value((c.FirstParameter()+c.LastParameter())/2); return (q.X(),q.Y(),q.Z())
def next_shell(s):
    ex=TopExp_Explorer(s,TopAbs_SHELL); return ex.Current()
def make():
    s=clean(fuse(dome(),*[pin16('x',c,BASE_X,+1) for c in PINS]))
    for c in PINS: s=root_fillet(s,'x',c,BASE_X)
    return s
PRINT_DOWN='+z'   # 印刷の向き：この向きの面をベッドに置く（形は make() の座標で作り、書き出すときに回す）
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'; save(print_pose(make(),PRINT_DOWN),f'{out}/arm_hand.step',f'{out}/arm_hand.stl')
