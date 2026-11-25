import sys,os,json
sys.path.append('/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
V=A.Vector;root=os.path.abspath('dream/DreamV4');d=A.openDocument(root+'/dreamV4-enclosure.FCStd');s=d.Part__Feature3727.Shape
rows=[]
for z in [40,42,43,44,45,46,47,48,49,50,50.9]:
 sec=s.common(Part.makeBox(30,20,.01,V(10,3,z)))
 bs=[]
 for sol in sec.Solids:
  b=sol.BoundBox;bs.append([b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax])
 rows.append(dict(z=z,sections=bs))
print(json.dumps(rows,indent=2))
s.exportBrep(root+'/v4_support/top_airflow_update/SwitchReference.brep')
pts,faces=s.tessellate(.02);json.dump(dict(points=[list(p) for p in pts],faces=[list(f) for f in faces]),open(root+'/v4_support/top_airflow_update/switch-mesh.json','w'))
