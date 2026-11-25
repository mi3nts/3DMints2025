"""Dense four-corner fabric perforations, with local ligament-preserving sizing."""
import math,json,os

def layout():
 rows=[]
 for j in range(11):
  Y=(j-5)/5
  for i in range(21):
   X=(i-10)/10
   x=44*X*(1-.22*(1-Y*Y));y=13.5+22.5*Y*(1-.22*(1-X*X))
   tension=.15*max(X**4,Y**4)+.85*X*X*Y*Y
   center=abs(X)<=.21 and abs(Y)<=.34
   major=2.0 if center else 2.0*(1+1.7*tension)
   minor=2.0 if center else 2.0-.35*tension
   angle=math.degrees(math.atan2(Y,X)) if not center else 0.
   rows.append(dict(row=j,col=i,X=X,Y=Y,u=x,y=y,major=major,minor=minor,angle=angle,center_circle=center,size_scale=1.))
 return rows

def build(Part,V,out):
 rows=layout()
 def profile(q):
  edge=Part.makeCircle(q['major']/2) if q['center_circle'] else Part.Ellipse(V(0,0,0),q['major']/2,q['minor']/2).toShape()
  face=Part.Face(Part.Wire([edge]));face.rotate(V(0,0,0),V(0,0,1),q['angle']);face.translate(V(q['u'],q['y'],0));return face
 pairs=[(i,j) for i,q in enumerate(rows) for j,r in enumerate(rows) if i<j and math.hypot(q['u']-r['u'],q['y']-r['y'])<10]
 for iteration in range(16):
  faces=[profile(q) for q in rows];factors=[1.]*len(rows);minimum=1e9;limiting=None
  for i,j in pairs:
   dist=faces[i].distToShape(faces[j])[0]
   if dist<minimum:minimum=dist;limiting=[(rows[i]['row'],rows[i]['col']),(rows[j]['row'],rows[j]['col'])]
   if dist<1.4001:
    reduction=(1.43-dist)/((rows[i]['minor']+rows[j]['minor'])/2)
    scale=max(.85,1-reduction)
    factors[i]=min(factors[i],scale);factors[j]=min(factors[j],scale)
  if minimum>=1.4:break
  for q,factor in zip(rows,factors):
   q['major']*=factor;q['minor']*=factor;q['size_scale']*=factor
 else:raise RuntimeError('Vent ligament sizing did not converge')
 vents=[];placed=[]
 for q,face in zip(rows,faces):
  th=math.radians(q['angle']);hx=math.hypot(q['major']/2*math.cos(th),q['minor']/2*math.sin(th));hy=math.hypot(q['major']/2*math.sin(th),q['minor']/2*math.cos(th))
  q['rear_blocked']=any(q['u']+hx>a and q['u']-hx<b and q['y']+hy>c and q['y']-hy<d for a,b,c,d in [(-42.2,-1.8,.5,25),(13,37,3.905,19.905)])
  for wall,side in [('X',-1),('X',1),('Z',-1),('Z',1)]:
   if wall=='Z' and side==1 and q['rear_blocked']:continue
   f=face.copy();f.translate(V(-q['u'],-q['y'],0));s=f.extrude(V(0,0,12))
   if wall=='X':
    s.rotate(V(0,0,0),V(0,1,0),side*90);s.translate(V(side*65,q['y'],-side*q['u']))
   else:
    if side<0:s.rotate(V(0,0,0),V(0,1,0),180)
    s.translate(V(side*q['u'],q['y'],side*65))
   vents.append(s);placed.append(dict(q,wall=wall,side=side))
 data=dict(mapping='x=44X[1-0.22(1-Y²)], y=13.5+22.5Y[1-0.22(1-X²)]',description='21x11 grid, exactly three times the original 11x7 field; rear port exclusions. Circular centers and radially stretched ellipses; local scaling preserves ligaments.',grid=[21,11],previous_grid=[11,7],field_hole_ratio=3,minimum_ligament=minimum,limiting_pair=limiting,holes=len(placed),major_range=[min(q['major'] for q in rows),max(q['major'] for q in rows)],minor_range=[min(q['minor'] for q in rows),max(q['minor'] for q in rows)],open_area=sum(math.pi*q['major']*q['minor']/4 for q in placed),layout=placed)
 json.dump(data,open(os.path.join(out,'vent-validation.json'),'w'),indent=2)
 return Part.makeCompound(vents),placed
