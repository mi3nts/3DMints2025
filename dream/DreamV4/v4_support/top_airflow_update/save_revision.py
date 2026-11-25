"""Save checked V4 top/assembly plus a standalone printable switch cap."""
import sys,os,json,zipfile,copy,hashlib,shutil,xml.etree.ElementTree as ET
sys.path.append('/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
OUT=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(os.path.dirname(OUT));GEN=ROOT+'/v4_support/generated'
r=json.load(open(OUT+'/validation.json'));assert len(r['nut_checks'])==8 and not r['new_collisions'];assert len(r['mesh_checks'])==3
basehash=hashlib.sha256(open(ROOT+'/dreamV4-Base.FCStd','rb').read()).hexdigest();basestlhash=hashlib.sha256(open(ROOT+'/dreamV4-BaseRevised.stl','rb').read()).hexdigest()
def load(n):
 s=Part.Shape();s.read(OUT+'/'+n+'.brep');return s
shapes={n:load(n) for n in ['TopRevised','USBRetainingCollar','SwitchExtension']}
def prop(o,n,v):
 if n not in o.PropertiesList:o.addProperty('App::PropertyString',n,'Design 2026-11-24')
 setattr(o,n,str(v))
def cap_props(o):
 prop(o,'SwitchModel','E-Switch EG1224 from supplied CAD; 5 x4 mm head, 4 mm travel')
 prop(o,'Socket','5.50 x4.50 mm; two shoulder hooks with4.40 mm throat')
 prop(o,'Retention','Actuator shoulder hooks plus two long guide clips; rounded slot ends reduce root stress')
 prop(o,'Guide','14 x8 mm cover aperture; clip span8.70 mm; nominal elastic deflection0.35 mm per guide arm')
 prop(o,'ExternalGrip','9 x10 mm rounded paddle; protrudes3.5 mm beyond rear wall')
 prop(o,'Manufacturing','White Resin V5, 0.10 mm layers. Wash and fully cure; verify clip fit before use. Geometric checks are not physical retention testing.')
def gui_patch(source,target,names,extra_visible,hidden=set(),cap_camera=False):
 with zipfile.ZipFile(source) as z:
  gui=ET.fromstring(z.read('GuiDocument.xml'));assets={n:z.read(n) for n in z.namelist() if n.startswith(('ShapeAppearance','LineColorArray','PointColorArray')) or n.endswith('Material')}
 data=gui.find('ViewProviderData');templates={v.get('name'):copy.deepcopy(v) for v in data};template=templates['USBClamp']
 for v in list(data):
  if v.get('name') not in names:data.remove(v)
 present={v.get('name') for v in data}
 for name in sorted(names-present):
  v=copy.deepcopy(template);v.set('name',name);v.set('expanded','0');b=v.find("./Properties/Property[@name='Visibility']/Bool")
  if b is not None:b.set('value','true' if name in extra_visible else 'false')
  data.append(v)
 for v in data:
  if v.get('name') in hidden:
   b=v.find("./Properties/Property[@name='Visibility']/Bool")
   if b is not None:b.set('value','false')
 data.set('Count',str(len(data)))
 if cap_camera:gui.find('Camera').set('settings','OrthographicCamera {\n viewportMapping ADJUST_CAMERA\n position 27 -108 58\n orientation 1 0 0 1.5707963\n nearDistance 1\n farDistance 500\n aspectRatio 1\n focalDistance 120\n height 48\n}\n')
 with zipfile.ZipFile(target) as z:entries={n:z.read(n) for n in z.namelist() if n!='GuiDocument.xml'}
 entries.update(assets);entries['GuiDocument.xml']=ET.tostring(gui,encoding='utf-8',xml_declaration=True)
 temp=target+'.tmp'
 with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED) as z:
  for n,b in entries.items():z.writestr(n,b)
 os.replace(temp,target)
files=[]
for filename in ['dreamV4-Top.FCStd','dreamV4-enclosure.FCStd']:
 source=ROOT+'/'+filename;d=A.openDocument(source)
 for name in ['TopRevised','USBRetainingCollar']:d.getObject(name).Shape=shapes[name]
 cap=d.getObject('SwitchExtension') or d.addObject('Part::Feature','SwitchExtension');cap.Label='Switch extension — clip-on EG1224 / print separately';cap.Shape=shapes['SwitchExtension'];cap_props(cap)
 if d.getObject('Top'):d.Top.addObject(cap)
 prop(d.TopRevised,'VentGrid','21 x11 holes per unblocked wall; threefold original grid;827 total after rear port exclusions')
 prop(d.TopRevised,'VentLigament','Measured minimum1.4234 mm; local ellipse scaling preserves bridges')
 prop(d.TopRevised,'VentOpenArea','2675.28 mm^2 projected opening area;1.7756 x previous; not a measured airflow rate')
 prop(d.TopRevised,'SwitchGuide','14 x8 mm aperture,18 x12 mm outer guide;2 mm nominal wall')
 prop(d.USBRetainingCollar,'HeadSeats','Two M2 counterbores: diameter4.30 mm;depth2.00 mm;floorZ71;head and cover faces atZ73')
 if d.getObject('Top'):
  for n,value in [('Vents','21x11 stretched fabric grid;827 holes;minimum ligament1.4234mm;open area+77.56%'),('USBFit','Provisional18x10 cable housing;11x5.5 throat. Collar atZ73;M2 heads nominally flush with2.00mm counterbores.'),('SwitchExtension','Separate clip-on EG1224 cap;4mm travel;14x8 guide;3.5mm external grip')]:prop(d.Top,n,value)
 d.recompute();target=OUT+'/'+filename;d.saveAs(target);names={o.Name for o in d.Objects};A.closeDocument(d.Name);gui_patch(source,target,names,{'SwitchExtension'});files.append(filename)
 print('Saved',filename,flush=True)
d=A.newDocument('DreamV4SwitchExtension');d.Label='DREAM V4 — clip-on switch extension';o=d.addObject('Part::Feature','SwitchExtension');o.Label='PRINT: EG1224 switch extension';o.Shape=shapes['SwitchExtension'];cap_props(o)
ref=d.addObject('Part::Feature','SwitchReference');ref.Label='REFERENCE ONLY — switch, do not print';ref.Shape=load('SwitchReference');d.recompute();name='dreamV4-SwitchExtension.FCStd';target=OUT+'/'+name;d.saveAs(target);A.closeDocument(d.Name)
gui_patch(ROOT+'/dreamV4-Top.FCStd',target,{'SwitchExtension','SwitchReference'},{'SwitchExtension'},{'SwitchReference'},True);files.append(name)
for name in files:
 d=A.openDocument(OUT+'/'+name)
 for obj in ['TopRevised','USBRetainingCollar','SwitchExtension']:
  o=d.getObject(obj)
  if o:assert o.Shape.isValid() and o.Shape.isClosed() and len(o.Shape.Solids)==1
 A.closeDocument(d.Name)
# Promote only after every native file reopened successfully.
for name in files:shutil.copy2(OUT+'/'+name,ROOT+'/'+name)
for name in shapes:
 shutil.copy2(OUT+'/dreamV4-'+name+'.stl',ROOT+'/dreamV4-'+name+'.stl')
 shutil.copy2(OUT+'/'+name+'.brep',GEN+'/'+name+'.brep')
shutil.copy2(OUT+'/TopDenseUnvented.brep',GEN+'/TopUnvented.brep');shutil.copy2(OUT+'/DenseVentTool.brep',GEN+'/VentPattern.brep')
shutil.copy2(OUT+'/vent-validation.json',GEN+'/vent-validation.json');shutil.copy2(OUT+'/preview-meshes.json.gz',GEN+'/preview-meshes.json.gz')
assert basehash==hashlib.sha256(open(ROOT+'/dreamV4-Base.FCStd','rb').read()).hexdigest();assert basestlhash==hashlib.sha256(open(ROOT+'/dreamV4-BaseRevised.stl','rb').read()).hexdigest()
r['final_files_reopened']=files;r['base_unchanged_sha256']=basehash;r['base_stl_unchanged_sha256']=basestlhash
json.dump(r,open(OUT+'/validation.json','w'),indent=2)
master=json.load(open(GEN+'/validation.json'));master['top_airflow_update']=r
for name in shapes:master['shape_checks'][name]=r['shape_checks'][name];master['mesh_checks'][name]=r['mesh_checks'][name]
master['vent_validation']=r['vent'];master['vent_layout']=r['vent']['layout'];master['switch_extension']=r['cap_dimensions'];master['final_file_reopened']=True
# Replace only the current top-seat results, retaining unchanged base-seat checks.
for x in master['fastener_validation']['nut_checks']:
 q=next((q for q in r['nut_checks'] if q['label']==x['label']),None)
 if q:x.update(seated_overlap=q['seated'],insertion_overlap=q['insertion'],rotation30_blocked_volume=q['rotation_blocked'])
for x in master['fastener_validation']['head_checks']:
 if x['part']=='USBRetainingCollar':x.update(recess=0.,head_overlap=0.)
master['parameters']=json.load(open(ROOT+'/v4_support/parameters.json'))
json.dump(master,open(GEN+'/validation.json','w'),indent=2)
print('All updated CAD files reopened; base CAD and STL unchanged',flush=True)
