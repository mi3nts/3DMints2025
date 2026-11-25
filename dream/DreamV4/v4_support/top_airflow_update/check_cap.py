import sys,os,json
sys.path.append('/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
V=A.Vector;OUT=os.path.dirname(os.path.abspath(__file__))
def load(n):
 s=Part.Shape();s.read(OUT+'/'+n+'.brep');return s
cap=load('SwitchExtension');switch=load('SwitchReference');top=load('TopDenseUnvented')
actuator=switch.common(Part.makeBox(20,16,15,V(15,5,42.0)));housing=switch.cut(actuator)
rows=[]
for dx in [0,-1,-2,-3,-4]:
 c=cap.copy();c.translate(V(dx,0,0));a=actuator.copy();a.translate(V(dx,0,0))
 r=dict(dx=dx,actuator_overlap=c.common(a).Volume,housing_overlap=c.common(housing).Volume,guide_overlap=c.common(top).Volume)
 print(r,flush=True);rows.append(r)
print('Seated and withdrawn contact checks',flush=True)
for dz in [-.2,.25,.5,1.]:
 c=cap.copy();c.translate(V(0,0,dz));print(dz,c.common(switch).Volume,flush=True)
json.dump(rows,open(OUT+'/cap-checks.json','w'),indent=2)
