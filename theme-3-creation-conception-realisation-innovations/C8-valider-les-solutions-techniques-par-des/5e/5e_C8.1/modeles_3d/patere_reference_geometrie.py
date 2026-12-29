"""Représentation géométrique du bras du modèle C8.1, sans calcul de résistance.
Dimensions issues de patere.py : L=60 mm, largeur=25 mm, épaisseur=12 mm.
Le support symbolique n'est pas une fixation de fabrication. Couleur neutre, aucun matériau choisi.
Blender : blender -b -t 4 --python patere_reference_geometrie.py
"""
import bpy, json, math
from mathutils import Vector
from pathlib import Path
out=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,color,rough=.42,metal=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*color,1)
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1)
    p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    return m
armmat=mat('Bras — couleur de repérage, pas un matériau',(.015,.22,.52),.37,.12)
wallmat=mat('Encastrement symbolique',(.26,.31,.36),.65)
stage=mat('Fond neutre',(.045,.065,.09),.75)
def box(name,loc,dimensions,material):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    ob=bpy.context.object;ob.name=name;ob.dimensions=dimensions
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    ob.data.materials.append(material);return ob
arm=box('Bras rectangulaire du modèle — 60 × 25 × 12 mm',(.030,0,0),(.060,.025,.012),armmat)
wall=box('Mur symbolique — dimensions hors modèle',(-.006,0,.001),(.012,.065,.068),wallmat)
wall['statut']='Support graphique uniquement, aucune cote de fixation ou de fabrication.'
arm['L_mm']=60;arm['largeur_mm']=25;arm['epaisseur_mm']=12
arm['statut']='Géométrie idéalisation en porte-à-faux; aucune simulation mécanique.'
box('Fond de studio',(0,0,-.037),(3,3,.008),stage)
scene=bpy.context.scene
scene.unit_settings.system='METRIC';scene.unit_settings.length_unit='MILLIMETERS'
scene.render.engine='CYCLES';scene.cycles.samples=96;scene.cycles.use_denoising=False
scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.24,.32,.44,1)
scene.world.node_tree.nodes['Background'].inputs[1].default_value=.5
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def lamp(name,loc,energy,size,color):
    bpy.ops.object.light_add(type='AREA',location=loc)
    o=bpy.context.object;o.name=name;o.data.energy=energy;o.data.shape='DISK';o.data.size=size;o.data.color=color;aim(o,(.022,0,0))
lamp('Lumière principale',(.08,-.09,.12),0.70,.085,(.84,.93,1))
lamp('Contrejour',(.06,.08,.08),0.52,.07,(1,.80,.62))
lamp('Remplissage',(-.025,-.03,.095),0.23,.07,(.78,.87,1))
bpy.ops.object.camera_add(location=(.115,-.18,.115));cam=bpy.context.object;cam.data.type='ORTHO'
cam.data.ortho_scale=.140;aim(cam,(.026,0,-.001));scene.camera=cam
scene.render.resolution_x=1440;scene.render.resolution_y=1000;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.view_settings.view_transform='AgX'
bpy.context.view_layer.update()
for actual,target in zip(arm.dimensions,(.06,.025,.012)): assert abs(actual-target)<1e-6
verts=[arm.matrix_world@v.co for v in arm.data.vertices];mins=[min(v[i] for v in verts) for i in range(3)];maxs=[max(v[i] for v in verts) for i in range(3)]
assert abs(mins[0])<1e-6 and abs(maxs[0]-.06)<1e-6
assert abs(wall.location.x+wall.dimensions.x/2)<1e-6
scene.render.filepath='//patere_reference_geometrie.png'
bpy.ops.wm.save_as_mainfile(filepath=str(out/'patere_reference_geometrie.blend'),compress=True)
bpy.ops.render.render(write_still=True)
(out/'patere_reference_geometrie.json').write_text(json.dumps({'unite':'mm','bras':{'longueur':60,'largeur':25,'epaisseur':12},'dimensions_bpy_m':list(arm.dimensions),'coordonnees_min_m':mins,'coordonnees_max_m':maxs,'tolerance_m':1e-6,'connexion_symbolique':'face du mur x=0, face du bras x=0','limites':'géométrie idéale uniquement, matériau non choisi, support symbolique, aucune simulation ou validation de résistance'},ensure_ascii=False,indent=2)+'\n')
