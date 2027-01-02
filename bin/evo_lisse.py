# A coller dans bin/auto.py juste avant la boucle des jantes : lisse un modele anguleux (rivale `riv`) et le repeint en bleu-noir.
import bmesh as _bm
def _desc(o):
    for c in o.children: yield c; yield from _desc(c)
for o in _desc(riv):
    if o.type=='MESH':
        b=_bm.new();b.from_mesh(o.data);_bm.ops.remove_doubles(b,verts=b.verts,dist=.0008);b.to_mesh(o.data);b.free()
        o.data.normals_split_custom_set([(0,0,0)]*len(o.data.loops))
        for p in o.data.polygons: p.use_smooth=True
        o.data.set_sharp_from_angle(angle=.9)
for m in bpy.data.materials:
    if m.name[:12] in('Material.048','Material.038') and m.node_tree:
        for q in m.node_tree.nodes:
            if q.type=='BSDF_PRINCIPLED':
                for k,v in {'Base Color':(.045,.05,.06,1),'Metallic':.6,'Roughness':.28,'Coat Weight':1,'Coat Roughness':.04}.items(): q.inputs[k].default_value=v
