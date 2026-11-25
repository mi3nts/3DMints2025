import sys,os,json
sys.path.append('/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
ROOT=os.path.abspath('dream/DreamV4');d=A.openDocument(ROOT+'/dreamV4-enclosure.FCStd')
items=[]
for o in d.DreamV3.OutListRecursive:
 if not hasattr(o,'Shape') or not o.Shape.Solids:continue
 b=o.Shape.BoundBox
 if b.XMax>14 and b.XMin<37 and b.YMax>6 and b.YMin<18 and b.ZMax>39:
  item=dict(name=o.Name,label=o.Label,volume=o.Shape.Volume,bbox=[b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax],solids=len(o.Shape.Solids))
  items.append(item)
print(json.dumps(items,indent=2),flush=True)
json.dump(items,open(ROOT+'/v4_support/top_airflow_update/switch-parts.json','w'),indent=2)
