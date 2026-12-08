# Limitless: ticker ribbon digits (built-in font, traced). Flat, lit from the front.
cu = bpy.data.curves.new("t", "FONT")
cu.body = "+2.41  148.20  -0.37  9031.6  +12.8  77.05  "
cu.size = 1.0
cu.extrude = 0.05
ob = bpy.data.objects.new("t", cu)
bpy.context.scene.collection.objects.link(ob)
ob.rotation_euler = (1.5708, 0, 0)
ob.data.materials.append(h.mat("amber", (1.0, 0.6, 0.15), emit=(1.0, 0.65, 0.2, 3)))
h.camera((13.2, -20, 0.36), (13.2, 0, 0.36), name="ticker", ortho=27)
RES = (1600, 70)
SAMPLES = 4
