import sys,os,json,math,hashlib,collections,gzip,zipfile
sys.path.append('/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart,Mesh
V=A.Vector;OUT=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(os.path.dirname(OUT));GEN=ROOT+'/v4_support/generated'
def load(n,folder=OUT):
 s=Part.Shape();s.read(folder+'/'+n+'.brep');return s
def bbox(s):
 b=s.BoundBox;return [b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax]
parts={n:load(n) for n in ['TopRevised','USBRetainingCollar','SwitchExtension']}
report=json.load(open(GEN+'/validation.json'));vent=json.load(open(OUT+'/vent-validation.json'))
with zipfile.ZipFile(ROOT+'/v4_support/superseded/V4-before-dense-vents-switch-cap-20261124.zip') as z:
 oldvent=json.loads(z.read('v4_support/generated/vent-validation.json'))
result=dict(vent=vent,shape_checks={},nut_checks=[],head_checks=[],cap_motion=[],cap_retention=[],cap_insertion=[],new_collisions=[],mating_checks={})
result['vent']['previous_open_area']=sum(math.pi*q['major']*q['minor']/4 for q in oldvent['layout'])
result['vent']['open_area_ratio']=vent['open_area']/result['vent']['previous_open_area']
assert vent['minimum_ligament']>=1.4 and vent['grid']==[21,11]
for name,s in parts.items():
 assert s.isValid() and s.isClosed() and len(s.Solids)==1
 result['shape_checks'][name]=dict(valid=True,closed=True,solids=1,volume=s.Volume,bbox=bbox(s))
# Real M3/M2 nut and insertion envelopes at all eight cover seats.
for r in report['nut_pockets']:
 if not r['label'].startswith(('closure','USB')):continue
 a=V(*r['axis']);u=V(*r['direction']);v=a.cross(u);af=5.5 if r['kind']=='M3' else 4.;h=2.4 if r['kind']=='M3' else 1.6;rad=af/math.sqrt(3);c=V(*r['point'])+a*(r['depth']+.15)
 pts=[c+u*(rad*math.cos(i*math.pi/3))+v*(rad*math.sin(i*math.pi/3)) for i in range(6)];nut=Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(a*h)
 coords=[(-rad,0),(-rad/2,-af/2),(r['entry']+rad/2,-af/2),(r['entry']+rad,0),(r['entry']+rad/2,af/2),(-rad/2,af/2)]
 pts=[c+u*x+v*y for x,y in coords];sweep=Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(a*h)
 rot=nut.copy();rot.rotate(V(*r['point']),a,30)
 values=dict(label=r['label'],seated=parts['TopRevised'].common(nut).Volume,insertion=parts['TopRevised'].common(sweep).Volume,rotation_blocked=parts['TopRevised'].common(rot).Volume)
 assert values['seated']<.001 and values['insertion']<.001 and values['rotation_blocked']>.01,values
 result['nut_checks'].append(values)
print('Eight cover nut seats checked',flush=True)
for x in [-35.,-9.]:
 head=Part.makeCylinder(1.9,2,V(x,12,71))
 overlap=parts['USBRetainingCollar'].common(head).Volume
 assert overlap<.001 and abs(head.BoundBox.ZMax-73)<1e-8
 result['head_checks'].append(dict(x=x,diameter=3.8,height=2,seating_z=71,head_top_z=73,cover_surface_z=73,overlap=overlap))
switch=load('SwitchReference');actuator=switch.common(Part.makeBox(20,16,15,V(15,5,42)));housing=switch.cut(actuator)
cap=parts['SwitchExtension'];top=parts['TopRevised']
for dx in [0,-.5,-1,-1.5,-2,-2.5,-3,-3.5,-4]:
 c=cap.copy();c.translate(V(dx,0,0));a=actuator.copy();a.translate(V(dx,0,0))
 vals=dict(dx=dx,actuator=c.common(a).Volume,housing=c.common(housing).Volume,cover=c.common(top).Volume)
 assert max(vals[k] for k in ['actuator','housing','cover'])<.001,vals
 result['cap_motion'].append(vals)
# Clip contact under outward withdrawal proves geometric capture. Actual
# deflection, tolerances and repeated use still need a cured-part fit test.
for dz in [.25,.5,1.]:
 c=cap.copy();c.translate(V(0,0,dz));vals=dict(withdrawal=dz,switch=c.common(switch).Volume,guide=c.common(top).Volume)
 assert vals['switch']>.01 and vals['guide']>.01,vals
 result['cap_retention'].append(vals)
# Exclude only the two deliberately flexible regions for insertion clearance.
flex=Part.makeCompound([Part.makeBox(8,3.0,8,V(23,10.405,42)),Part.makeBox(3.7,9.5,12,V(25.15,7.155,52.5))])
rigid=cap.cut(flex)
for dz in [0,.5,1,2,4,6,8,10]:
 c=rigid.copy();c.translate(V(0,0,dz));a=c.common(switch).Volume;b=c.common(top).Volume
 assert a<.001 and b<.001,(dz,a,b)
 result['cap_insertion'].append(dict(offset=dz,rigid_switch_overlap=a,rigid_cover_overlap=b))
print('Cap travel, capture, and rigid insertion path checked',flush=True)
D=A.openDocument(ROOT+'/dreamV4-enclosure.FCStd');count=0
for o in D.DreamV3.OutListRecursive:
 if not hasattr(o,'Shape') or not o.Shape.Solids:continue
 count+=1
 if o.Name=='Part__Feature3727':continue
 for dx in [0,-4]:
  c=cap.copy();c.translate(V(dx,0,0))
  if c.BoundBox.intersect(o.Shape.BoundBox):
   overlap=c.common(o.Shape).Volume
   if overlap>.001:result['new_collisions'].append([o.Name,dx,overlap])
assert not result['new_collisions'],result['new_collisions'];result['reference_parts_checked']=count
# The only added cover material is the enlarged guide at Z>=54. All actual
# electronics reference envelopes end at Z51, proving >=3mm guide clearance.
maxz=max(o.Shape.BoundBox.ZMax for o in D.DreamV3.OutListRecursive if hasattr(o,'Shape') and o.Shape.Solids)
assert maxz<54;result['new_guide_to_electronics_gap']=54-maxz
for name in ['BaseRevised','USBClamp']:
 s=load(name,GEN);result['mating_checks'][name]=parts['TopRevised'].common(s).Volume
 assert result['mating_checks'][name]<.001
for a,b in [('TopRevised','USBRetainingCollar'),('SwitchExtension','USBRetainingCollar')]:
 result['mating_checks'][a+'/'+b]=parts[a].common(parts[b]).Volume;assert result['mating_checks'][a+'/'+b]<.001
# Standardized individual STL orientation; current base meshes are not changed.
result['mesh_checks']={};preview={}
for name,s in parts.items():
 ps=s.copy()
 if name=='TopRevised':ps.rotate(V(),V(1,0,0),90)
 elif name=='SwitchExtension':ps.rotate(V(),V(1,0,0),90)
 b=ps.BoundBox;ps.translate(V(-b.XMin,-b.YMin,-b.ZMin))
 m=MeshPart.meshFromShape(Shape=ps,LinearDeflection=.035,AngularDeflection=.10,Relative=False)
 if not m.isSolid() or m.hasNonManifolds():
  p,f=m.Topology;p=[tuple(round(v,5) for v in x) for x in p];m=Mesh.Mesh([tuple(p[i] for i in t) for t in f]);m.removeDuplicatedPoints();m.removeDuplicatedFacets();m.fixDegenerations();m.harmonizeNormals()
 p,f=m.Topology;edges=collections.Counter(tuple(sorted((a,b))) for t in f for a,b in zip(t,t[1:]+t[:1]))
 assert m.isSolid() and not m.hasNonManifolds() and all(v==2 for v in edges.values()),name
 path=OUT+'/dreamV4-'+name+'.stl';m.write(path)
 result['mesh_checks'][name]=dict(solid=True,nonmanifold=False,edge_defects=0,facets=m.CountFacets,sha256=hashlib.sha256(open(path,'rb').read()).hexdigest())
 pts,faces=s.tessellate(.08);preview[name]=dict(points=[list(p) for p in pts],faces=[list(f) for f in faces])
for name in ['BaseRevised','USBClamp']:
 s=load(name,GEN);p,f=s.tessellate(.12);preview[name]=dict(points=[list(x) for x in p],faces=[list(x) for x in f])
p,f=D.MintsIcon.Mesh.Topology;preview['MintsIcon']=dict(points=[list(x) for x in p],faces=[list(x) for x in f]);p,f=switch.tessellate(.05);preview['SwitchReference']=dict(points=[list(x) for x in p],faces=[list(x) for x in f])
with gzip.open(OUT+'/preview-meshes.json.gz','wt') as f:json.dump(preview,f)
result['cap_dimensions']=dict(actuator_head=[5,4],socket=[5.5,4.5],travel=4,stem=[6.2,7],projection=3.5,actuator_hook_throat=4.4,guide_clip_span=8.7,guide_aperture=[14,8],material='White V5',physical_fit_test_required=True)
json.dump(result,open(OUT+'/validation.json','w'),indent=2)
print('VALIDATED',count,'references;',len(vent['layout']),'vents;',len(result['mesh_checks']),'watertight meshes',flush=True)
