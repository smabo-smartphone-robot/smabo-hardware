"""寸法を数字で決めて部品を作るための小さな道具（OCP = Open CASCADE）"""
import math
from OCP.gp import gp_Pnt,gp_Ax2,gp_Dir,gp_Vec,gp_Trsf,gp_Ax1
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox,BRepPrimAPI_MakeCylinder,BRepPrimAPI_MakePrism
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse,BRepAlgoAPI_Cut,BRepAlgoAPI_Common
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform,BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.TopTools import TopTools_ListOfShape
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs,STEPControl_Reader
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.Interface import Interface_Static
AX={'x':gp_Dir(1,0,0),'y':gp_Dir(0,1,0),'z':gp_Dir(0,0,1)}
def box(x0,y0,z0,x1,y1,z1):
    """2つの角の座標で箱を作る"""
    return BRepPrimAPI_MakeBox(gp_Pnt(min(x0,x1),min(y0,y1),min(z0,z1)),gp_Pnt(max(x0,x1),max(y0,y1),max(z0,z1))).Shape()
def cyl(ax,c,r,a0,a1):
    """軸の向き ax、軸の位置 c（ほかの2つの座標）、半径 r、軸の向きの範囲 a0..a1 の円柱"""
    i='xyz'.index(ax); p=[0,0,0]; o=[k for k in range(3) if k!=i]; p[o[0]],p[o[1]]=c; p[i]=a0
    return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(*p),AX[ax]),r,a1-a0).Shape()
def prism(ax,pts,a0,a1):
    """軸に直角な面の多角形 pts（ほかの2つの座標）を、軸の向きに a0..a1 だけ押し出す"""
    i='xyz'.index(ax); o=[k for k in range(3) if k!=i]; poly=BRepBuilderAPI_MakePolygon()
    for u,v in pts:
        p=[0,0,0]; p[o[0]],p[o[1]]=u,v; p[i]=a0; poly.Add(gp_Pnt(*p))
    poly.Close(); f=BRepBuilderAPI_MakeFace(poly.Wire()).Face(); d=[0,0,0]; d[i]=a1-a0
    return BRepPrimAPI_MakePrism(f,gp_Vec(*d)).Shape()
def _bool(op,a,bs):
    if not isinstance(bs,(list,tuple)): bs=[bs]
    A=TopTools_ListOfShape(); A.Append(a); T=TopTools_ListOfShape()
    for b in bs: T.Append(b)
    o=op(); o.SetArguments(A); o.SetTools(T); o.SetFuzzyValue(1e-5); o.Build()
    assert o.IsDone(); return o.Shape()
def fuse(a,*bs): return _bool(BRepAlgoAPI_Fuse,a,list(bs))
def cut(a,*bs): return _bool(BRepAlgoAPI_Cut,a,list(bs))
def common(a,b): return _bool(BRepAlgoAPI_Common,a,[b])
def move(s,dx=0,dy=0,dz=0):
    t=gp_Trsf(); t.SetTranslation(gp_Vec(dx,dy,dz)); return BRepBuilderAPI_Transform(s,t,True).Shape()
def rotate(s,ax,deg,c=(0,0,0)):
    t=gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(*c),AX[ax]),math.radians(deg)); return BRepBuilderAPI_Transform(s,t,True).Shape()
def mirror(s,ax,c=0.0):
    from OCP.gp import gp_Ax2 as A2
    t=gp_Trsf(); p=[0,0,0]; p['xyz'.index(ax)]=c; t.SetMirror(A2(gp_Pnt(*p),AX[ax])); return BRepBuilderAPI_Transform(s,t,True).Shape()
def matrix(s,M):
    """4x4（上の3行）の行列で動かす（回転と平行移動だけ）"""
    t=gp_Trsf(); t.SetValues(*[float(v) for r in M[:3] for v in r]); return BRepBuilderAPI_Transform(s,t,True).Shape()
def read(p):
    r=STEPControl_Reader(); r.ReadFile(p); r.TransferRoots(); return r.OneShape()
def clean(s):
    u=ShapeUpgrade_UnifySameDomain(s,True,True,True); u.Build(); return u.Shape()
def volume(s):
    g=GProp_GProps(); BRepGProp.VolumeProperties_s(s,g); return g.Mass()
STL_LIN,STL_ANG=0.02,0.3     # STL の三角形の細かさ：面からのずれ（mm）と角度（rad）
def save(s,step,stl=None):
    s=clean(s); assert BRepCheck_Analyzer(s).IsValid(),'invalid shape'
    Interface_Static.SetCVal_s('write.step.schema','AP214')
    w=STEPControl_Writer(); w.Transfer(s,STEPControl_AsIs); w.Write(step)
    if stl:
        BRepMesh_IncrementalMesh(s,STL_LIN,False,STL_ANG,True); sw=StlAPI_Writer(); sw.ASCIIMode=False; sw.Write(s,stl)
    return s
from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_EDGE,TopAbs_VERTEX
from OCP.TopoDS import TopoDS
from OCP.BRep import BRep_Tool
def edges_where(s,pred):
    """すべての頂点が pred(x,y,z) を満たす辺を集める"""
    out=[]; e=TopExp_Explorer(s,TopAbs_EDGE)
    while e.More():
        ed=TopoDS.Edge_s(e.Current()); v=TopExp_Explorer(ed,TopAbs_VERTEX); ok=True; n=0
        while v.More():
            p=BRep_Tool.Pnt_s(TopoDS.Vertex_s(v.Current())); n+=1
            if not pred(p.X(),p.Y(),p.Z()): ok=False
            v.Next()
        if ok and n: out.append(ed)
        e.Next()
    return out
def fillet(s,r,edges):
    """辺を半径 r で丸める"""
    f=BRepFilletAPI_MakeFillet(s)
    for ed in edges: f.Add(r,ed)
    f.Build(); assert f.IsDone(),'fillet failed'; return f.Shape()
from OCP.BRepFilletAPI import BRepFilletAPI_MakeChamfer
def chamfer(s,d,edges):
    """辺を、両側に d ずつの面取りにする"""
    mk=BRepFilletAPI_MakeChamfer(s)
    for e in edges: mk.Add(d,e)
    mk.Build(); return mk.Shape()
def ngon(n,apothem,rot0=0.0):
    """平らな面までの距離 apothem の正 n 角形の頂点（最初の面の向きが rot0 度）"""
    R=apothem/math.cos(math.pi/n); return [(R*math.cos(math.radians(rot0)+math.pi/n*(2*k+1)),R*math.sin(math.radians(rot0)+math.pi/n*(2*k+1))) for k in range(n)]
def pin16(ax,c,a_root,direction,apothem=2.5,length=3.0,tip_r=0.4,tip='round',rot=0.0):
    """元の部品と同じ位置決めのピン：正16角柱、先の縁を tip_r で丸める（tip='chamfer' なら面取り）。rot は最初の面の向き（度）。
    ax の向きに、a_root から direction(+1/-1) の側へ length だけ出す。根元の丸めは fuse したあとに root_fillet で付ける。"""
    i='xyz'.index(ax); o=[k for k in range(3) if k!=i]
    pts=[(c[0]+u,c[1]+v) for u,v in ngon(16,apothem,rot)]
    a_tip=a_root+direction*length; s=prism(ax,pts,min(a_root,a_tip),max(a_root,a_tip))
    def at_tip(x,y,z):
        P=(x,y,z); return abs(P[i]-a_tip)<1e-6
    if tip=='chamfer': return chamfer(s,tip_r,edges_where(s,at_tip))
    return fillet(s,tip_r,edges_where(s,at_tip))
def pin(ax,c,a_root,direction,apothem=2.5,length=3.0,n=16):
    """角を丸めない位置決めのピン：正 n 角柱（平らな面が軸の向きに並ぶ）。ax の向きに、a_root から direction(+1/-1) の側へ length だけ出す。"""
    a_tip=a_root+direction*length
    return prism(ax,[(c[0]+u,c[1]+v) for u,v in ngon(n,apothem)],min(a_root,a_tip),max(a_root,a_tip))
def root_fillet(s,ax,c,a_root,apothem=2.5,r=0.4):
    """ピンの根元（ax=a_root の面とピンの角柱の境目）を半径 r で丸める"""
    i='xyz'.index(ax); o=[k for k in range(3) if k!=i]; R=apothem/math.cos(math.pi/16)
    def pred(x,y,z):
        P=(x,y,z); d=math.hypot(P[o[0]]-c[0],P[o[1]]-c[1]); return abs(P[i]-a_root)<1e-6 and apothem-1e-4<=d<=R+1e-4
    return fillet(s,r,edges_where(s,pred))
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCone
def hole(ax,c,a_face,into,r,depth,chamfer=0.0):
    """面 ax=a_face から into(+1/-1) の向きに掘る穴の形（半径 r、深さ depth、入口の45°の面取り chamfer）。cut に渡す。"""
    i='xyz'.index(ax); o=[k for k in range(3) if k!=i]
    a_end=a_face+into*depth; s=cyl(ax,c,r,min(a_face,a_end),max(a_face,a_end))
    ext=cyl(ax,c,r+chamfer,min(a_face,a_face-into*1.0),max(a_face,a_face-into*1.0))   # 面の外側へ少しはみ出す
    s=fuse(s,ext)
    if chamfer>0:
        p=[0,0,0]; p[o[0]],p[o[1]]=c; p[i]=a_face
        d=[0,0,0]; d[i]=into; cone=BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(*p),gp_Dir(*d)),r+chamfer,r,chamfer).Shape()
        s=fuse(s,cone)
    return s
def circle_pts(cx,cy,r,a0,a1,n=1):
    return [(cx+r*math.cos(math.radians(a0+(a1-a0)*k/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)]
def hull2(ax,c0,r0,c1,r1,a0,a1):
    """2つの円（中心 c0・c1、半径 r0・r1）を外側の接線でつないだ形を ax の向きに押し出す"""
    dx,dy=c1[0]-c0[0],c1[1]-c0[1]; d=math.hypot(dx,dy); ux,uy=dx/d,dy/d; nx,ny=-uy,ux
    s=(r0-r1)/d; ct=math.sqrt(1-s*s)   # 接線の向き
    def tp(c,r,sg):
        vx=s*ux+sg*ct*nx; vy=s*uy+sg*ct*ny; return (c[0]+r*vx,c[1]+r*vy)
    poly=[tp(c0,r0,1),tp(c1,r1,1),tp(c1,r1,-1),tp(c0,r0,-1)]
    return fuse(prism(ax,poly,a0,a1),cyl(ax,c0,r0,a0,a1),cyl(ax,c1,r1,a0,a1))

def print_pose(s,down):
    """印刷の向きに回す。down（'+x'・'-y' など）の向きの面を下にして、いちばん下を z=0 に置く"""
    from OCP.Bnd import Bnd_Box
    from OCP.BRepBndLib import BRepBndLib
    i='xyz'.index(down[1]); d=[0.0,0.0,0.0]; d[i]=1.0 if down[0]=='+' else -1.0
    v=[d[1]*-1.0-d[2]*0.0, d[2]*0.0-d[0]*-1.0, 0.0]   # d × (0,0,-1)
    c=-d[2]
    if abs(v[0])+abs(v[1])<1e-9: R=[[1,0,0],[0,1,0],[0,0,1]] if c>0 else [[1,0,0],[0,-1,0],[0,0,-1]]
    else:
        vx=[[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]
        vx2=[[sum(vx[a][k]*vx[k][b] for k in range(3)) for b in range(3)] for a in range(3)]
        R=[[(1.0 if a==b else 0.0)+vx[a][b]+vx2[a][b]/(1+c) for b in range(3)] for a in range(3)]
    s=matrix(s,[R[0]+[0.0],R[1]+[0.0],R[2]+[0.0]])
    b=Bnd_Box(); BRepBndLib.AddOptimal_s(s,b,False,False); z0=b.CornerMin().Z()   # 曲面でも正確な外形
    return move(s,dz=-z0)
