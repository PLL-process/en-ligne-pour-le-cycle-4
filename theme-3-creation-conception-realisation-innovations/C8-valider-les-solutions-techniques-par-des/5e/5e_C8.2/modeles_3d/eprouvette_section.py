"""Section pédagogique C8.2, 5 × 2 mm. Ne définit pas une éprouvette complète.
Longueur du fragment visible purement graphique : 12 mm, valeur NON issue du TP.
Le plan de section est exact. Ni mors, charge, calcul, ni rupture ne sont modélisés.
"""
import bpy,json
from mathutils import Vector
from pathlib import Path
out=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,color,rough=.45):
    m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*color,1)
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=rough
    return m
main=mat('Fragment symbolique – couleur neutre',(.03,.24,.50))
face=mat('Face de section exacte',(.08,.65,.82),.3)
back=mat('Fond',(.035,.055,.085),.8)
# x = largeur (5 mm); y = épaisseur (2 mm); z = axe longitudinal (non coté).
verts=[(-.0025,-.001,0),(.0025,-.001,0),(.0025,.001,0),(-.0025,.001,0),
       (-.0025,-.001,-.012),(.0025,-.001,-.012),(.0025,.001,-.012),(-.0025,.001,-.012)]
faces=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
mesh=bpy.data.meshes.new('Section et fragment illustratif');mesh.from_pydata(verts,[],faces);mesh.update()
ob=bpy.data.objects.new('Section 5 × 2 mm — fragment NON coté',mesh);bpy.context.collection.objects.link(ob)
ob.data.materials.append(main);ob.data.materials.append(face);ob.data.polygons[0].material_index=1
ob['largeur_mm']=5;ob['epaisseur_mm']=2;ob['longueur_reelle']='non fournie';ob['fragment_graphique_mm']=12
ob['statut']='Section exacte. Le fragment 12 mm est illustratif et ne représente ni longueur utile ni cote de fabrication.'
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-.0135));floor=bpy.context.object;floor.name='Fond de studio';floor.dimensions=(.5,.5,.003);floor.data.materials.append(back)
scene=bpy.context.scene
scene.unit_settings.system='METRIC';scene.unit_settings.length_unit='MILLIMETERS'
scene.render.engine='CYCLES';scene.cycles.samples=64;scene.cycles.use_denoising=False
scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.24,.32,.44,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.5
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def lamp(name,loc,energy,size,color):
    bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name;o.data.energy=energy;o.data.shape='DISK';o.data.size=size;o.data.color=color;aim(o,(0,0,-.004))
lamp('Principale',(.012,-.015,.022),.025,.016,(.84,.93,1))
lamp('Contour',(-.012,.013,.01),.02,.013,(1,.80,.62))
lamp('Remplissage',(.006,.015,.017),.011,.016,(.78,.87,1))
bpy.ops.object.camera_add(location=(.02,-.029,.025));cam=bpy.context.object;cam.data.type='ORTHO';cam.data.clip_start=.0001;cam.data.clip_end=2;cam.data.ortho_scale=.021;aim(cam,(0,0,-.0056));scene.camera=cam
scene.render.resolution_x=1000;scene.render.resolution_y=1000;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.view_settings.view_transform='AgX'
bpy.context.view_layer.update()
for actual,target in zip(ob.dimensions[:2],(.005,.002)):assert abs(actual-target)<1e-6
assert abs(ob.data.polygons[0].area-1e-5)<1e-8
scene.render.filepath='//eprouvette_section.png'
bpy.ops.wm.save_as_mainfile(filepath=str(out/'eprouvette_section.blend'),compress=True)
bpy.ops.render.render(write_still=True)
(out/'eprouvette_section.json').write_text(json.dumps({'section_mm':[5,2],'section_mm2':10,'longueur_reelle_mm':None,'fragment_graphique_mm':12,'dimensions_bpy_m':list(ob.dimensions),'aire_face_m2':ob.data.polygons[0].area,'limites':'Aucun modèle complet, aucune validation industrielle, aucun calcul de résistance. Longueur représentée uniquement illustrative.'},ensure_ascii=False,indent=2)+'\n')
