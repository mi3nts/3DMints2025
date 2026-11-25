"""Dense V4 top, truly flush M2 collar seats, and an EG1224 clip-on extension."""
import sys,os,json,math
sys.path.append('/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart,Mesh
V=A.Vector
OUT=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(os.path.dirname(OUT));GEN=os.path.join(ROOT,'v4_support/generated')
def load(p):
 s=Part.Shape();s.read(p);return s
def box(x,y,z,w,h,d):return Part.makeBox(w,h,d,V(x,y,z))
def rounded_z(cx,cy,w,h,z,d,r):
 s=box(cx-w/2,cy-h/2,z,w,h,d)
 return s.makeFillet(r,[e for e in s.Edges if e.BoundBox.ZLength>d-.001 and e.BoundBox.XLength<.001 and e.BoundBox.YLength<.001])
def fuse(parts):return parts[0].multiFuse(parts[1:]).removeSplitter()
def fillet_edges(s,r,predicate):
 es=[e for e in s.Edges if predicate(e)]
 if not es:return s
 t=s.makeFillet(r,es);assert t.isValid() and len(t.Solids)==1;return t
def save(name,s):
 assert s.isValid() and s.isClosed() and len(s.Solids)==1,name
 s.exportBrep(OUT+'/'+name+'.brep');print(name,'valid',s.Volume,'mm3',flush=True)

# Reconstruct the collar to raise the head seating floor from Z70.8 to Z71.
collar=rounded_z(-22,12,34,16,68.7,4.3,2)
collar=collar.cut(rounded_z(-22,12,11,5.5,68.5,5,2))
for x in [-35.,-9.]:
 collar=collar.cut(Part.makeCylinder(1.2,5,V(x,12,68.5)))
 collar=collar.cut(Part.makeCylinder(2.15,2.1,V(x,12,71.0)))
save('USBRetainingCollar',collar)

# Local cap coordinates: X slides; Y is actuator thickness; Z points outside.
# CAD actuator center is X27/Y11.905, tip Z51; shoulder Z42.5.
# The socket permits installation through the cover from outside.
outer=rounded_z(0,0,7.1,6.4,43.,9.5,.6)
cavity=rounded_z(0,0,5.5,4.5,41,10.25,.2)
socket=outer.cut(cavity)
# Isolate two 0.8 mm side cantilevers; the last 2.8 mm of the socket is a
# rigid drive collar, transmitting slide force without flexing the clip arms.
for x in [-3.8,2.45]:
 for y in [-2.35,1.2]:
  cut=box(x,y,42.8,1.4,1.15,6.7)
  cut=fillet_edges(cut,.4,lambda e:e.BoundBox.XLength>1.399 and abs(e.CenterOfMass.z-49.5)<.001)
  socket=socket.cut(cut)
# Two hook-ended arms. A 0.55 mm overhang catches the actuator's 4 mm neck
# beneath its 5 mm head. The nominal 0.30 mm insertion deflection occurs only on fit.
arms=[]
for side in [-1,1]:
 # Build positive-X arm and mirror its X coordinate for the other side.
 pts=[(2.75,42.08),(3.55,42.08),(3.55,50.2),(2.75,50.2),(2.75,42.45),(2.2,42.45),(2.2,42.26)]
 poly=Part.makePolygon([V(side*x,-1.2,z) for x,z in pts]+[V(side*pts[0][0],-1.2,pts[0][1])])
 arm=Part.Face(poly).extrude(V(0,2.4,0));arms.append(arm)
# Solid rounded shank and external paddle; paddle limits inward overtravel.
stem=rounded_z(0,0,6.2,7.0,51.7,22.0,.8)
grip=rounded_z(0,0,9,10,73.25,3.25,2.)
grip=fillet_edges(grip,.5,lambda e:e.BoundBox.ZLength<.001 and abs(e.BoundBox.ZMin-76.5)<.001)
# Low-strain guide clips provide a second positive retention point behind the
# inner guide mouth. Rounded release ramps permit deliberate removal.
for side in [-1,1]:
 y0=2.15 if side==1 else -2.7
 cut=box(-1.4,y0,52.6,2.8,.55,11.4)
 cut=fillet_edges(cut,.25,lambda e:e.BoundBox.XLength>2.799 and abs(e.CenterOfMass.z-64)<.001)
 stem=stem.cut(cut)
 for x in [-1.8,1.4]:
  cut=box(x,2.15 if side==1 else -3.7,52.6,.4,1.55,11.4)
  cut=fillet_edges(cut,.19,lambda e:e.BoundBox.YLength>1.549 and abs(e.CenterOfMass.z-64)<.001)
  stem=stem.cut(cut)
 stem=stem.cut(box(-1.4,2.6 if side==1 else -3.7,52.6,2.8,1.1,.4))
 # Insertion ramp faces the switch; return ramp limits removal force.
 yz=[(3.5,53.0),(4.35,53.6),(4.35,53.8),(3.5,54.2)]
 wire=Part.makePolygon([V(-1.4,side*y,z) for y,z in yz]+[V(-1.4,side*yz[0][0],yz[0][1])])
 stem=stem.fuse(Part.Face(wire).extrude(V(2.8,0,0)))
cap=fuse([socket,stem,grip]+arms)
# Rounded slot ends above define the spring-root radii directly.
cap.translate(V(27,11.905,0));save('SwitchExtension',cap)

if '--cap-only' in sys.argv:raise SystemExit(0)

# Open the guide to 14 x8 mm for the clip socket to pass during assembly;
# retain a 2 mm minimum guide wall through the 18 x12 outer profile.
unvented=load(GEN+'/TopUnvented.brep')
guide=rounded_z(25,11.905,18,12,54,15.5,2.5)
opening=rounded_z(25,11.905,14,8,53.5,23,1.5)
unvented=unvented.fuse(guide).cut(opening).removeSplitter();save('TopDenseUnvented',unvented)
sys.path.insert(0,os.path.dirname(OUT))
from fabric_vents import build as build_vents
vents,_=build_vents(Part,V,OUT)
vents.exportBrep(OUT+'/DenseVentTool.brep')
print('Cutting dense vent field',flush=True)
top=unvented.cut(vents).removeSplitter();save('TopRevised',top)
