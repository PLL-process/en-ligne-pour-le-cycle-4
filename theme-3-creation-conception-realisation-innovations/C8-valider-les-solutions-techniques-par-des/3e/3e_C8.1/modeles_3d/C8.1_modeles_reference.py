"""Modèles exacts pour la composition C8.1, pas une simulation mécanique.
Blender 4.3.2, mètres : tube aluminium Ø50 × 3, rond acier plein Ø20, H=2 m.
"""
import bpy, math, os, json
from mathutils import Vector
from pathlib import Path
out=Path(__file__).parent
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
def mat(n,color,metal=0,rough=.35):
 m=bpy.data.materials.new(n); m.diffuse_color=(*color,1); m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*color,1); p.inputs['Metallic'].default_value=metal; p.inputs['Roughness'].default_value=rough;return m
alu=mat("Aluminium",(.57,.60,.63),.78,.24); acier=mat("Acier",(.27,.29,.32),.75,.28); sol=mat("Support neutre",(.10,.15,.19),.1,.58); fond=mat("Fond",(.028,.057,.085),.0,.8)
def cyl_annulus(n,x,outer,inner,h,m):
 N=128; v=[]; f=[]
 for z in (0,h):
  for r in (outer,inner):
   v += [(x+r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N),z) for i in range(N)]
 for i in range(N):
  j=(i+1)%N
  f += [(i,j,2*N+j,2*N+i),(N+j,N+i,3*N+i,3*N+j),(2*N+i,2*N+j,3*N+j,3*N+i),(j,i,N+i,N+j)]
 mesh=bpy.data.meshes.new(n);mesh.from_pydata(v,[],f);mesh.update();o=bpy.data.objects.new(n,mesh);bpy.context.collection.objects.link(o);o.data.materials.append(m)
 for k,p in enumerate(mesh.polygons):p.use_smooth=k%4 in (0,1)
 return o
def cube(n,loc,dimensions,m):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.dimensions=dimensions;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m);return o
tube=cyl_annulus("Tube aluminium Ø50 x 3",-.31,.025,.022,2,alu)
bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=.010,depth=2,location=(.31,0,1));bar=bpy.context.object;bar.name="Barre pleine acier Ø20";bar.data.materials.append(acier)
for p in bar.data.polygons:p.use_smooth=len(p.vertices)==4
for x in (-.31,.31):cube("Socle visuel neutre",(x,0,-.025),(.23,.23,.05),sol)
cube("Sol",(0,0,-.1),(200,200,.1),fond)
scene=bpy.context.scene
scene.render.engine='CYCLES';scene.cycles.samples=24;scene.cycles.use_denoising=False
scene.world.color=(.3,.3,.3); scene.world.use_nodes=True; scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.24,.32,.46,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.5
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def lamp(name,loc,energy,size,color):
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name;o.data.energy=energy;o.data.shape='DISK';o.data.size=size;o.data.color=color;aim(o,(0,0,1.1))
lamp("Soft key",(-2,-3,3.8),550,3,(.8,.91,1));lamp("Warm rim",(1.5,2,3.2),800,2,(1,.78,.51));lamp("Fill",(2,-2,1.8),250,2,(.66,.86,1))
bpy.ops.object.camera_add(location=(1.1,-5,2.4));cam=bpy.context.object; cam.data.type='ORTHO';cam.data.ortho_scale=2.5;aim(cam,(0,0,1.0));scene.camera=cam
scene.render.resolution_x=1024;scene.render.resolution_y=1024;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.view_settings.view_transform='AgX';scene.render.filepath=str(out/'C8.1_reference_pleine_hauteur.png')
bpy.context.view_layer.update()
for o,diam in [(tube,.05),(bar,.02)]:
 assert abs(o.dimensions.x-diam)<1e-6 and abs(o.dimensions.y-diam)<1e-6 and abs(o.dimensions.z-2)<1e-6,(o.name,o.dimensions[:])
scene.render.filepath='//C8.1_reference_pleine_hauteur.png'
bpy.ops.wm.save_as_mainfile(filepath=str(out/'C8.1_reference_geometrie.blend'))
bpy.ops.render.render(write_still=True)
# Close up of the two ends from above, translated horizontally only for the close view.
tube.location.x=.26;bar.location.x=.05
cam.location=(0,-.13,2.22);cam.data.ortho_scale=.20;aim(cam,(0,0,1.98))
scene.render.resolution_x=1200;scene.render.resolution_y=800;scene.render.filepath=str(out/'C8.1_reference_sections.png')
bpy.ops.render.render(write_still=True)
(out/'C8.1_reference_geometrie.json').write_text(json.dumps({"unite":"m","hauteur":2,"tube":{"diametre_exterieur":.05,"epaisseur":.003,"diametre_interieur":.044},"barre":{"diametre":.02,"pleine":True},"rapport_diametres":2.5,"meshes":"dimensions vérifiées via bpy; visualisation statique, aucune simulation du vent"},ensure_ascii=False,indent=2))
