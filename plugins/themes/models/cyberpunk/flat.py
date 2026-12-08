# Flat "vector-ready" shading for the environments: an emission-only material whose
# brightness depends on face orientation and camera distance (depth fog), so a render
# is a set of crisp flat facets that trace.py turns into clean tone layers. No lights,
# no noise, a few samples are enough. Exec'd by canyon.py and street.py.
import bpy


def flatmat(name, side=0.32, front=0.18, top=0.45, fog=0.42, near=20.0, far=300.0, glow=0.0):
    """side: faces whose normal is +-X (facing the street), front: +-Y, top: +Z.
    The result is mixed toward `fog` with distance (near..far). glow > 0: plain emitter."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N = nt.nodes.new
    out = N("ShaderNodeOutputMaterial")
    em = N("ShaderNodeEmission")
    nt.links.new(em.outputs[0], out.inputs[0])
    if glow:
        em.inputs["Strength"].default_value = glow
        return m
    geo = N("ShaderNodeNewGeometry")
    sep = N("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Normal"], sep.inputs[0])

    def math(op, a, b):
        n = N("ShaderNodeMath")
        n.operation = op
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                nt.links.new(v, n.inputs[i])
        return n.outputs[0]

    ax = math("ABSOLUTE", sep.outputs[0], 0)
    ay = math("ABSOLUTE", sep.outputs[1], 0)
    az = math("MAXIMUM", sep.outputs[2], 0)
    # weighted orientation tone: dominant axis wins on a box
    tone = math("ADD", math("ADD", math("MULTIPLY", math("POWER", ax, 4), side),
                            math("MULTIPLY", math("POWER", ay, 4), front)),
                math("MULTIPLY", math("POWER", az, 4), top))
    cam = N("ShaderNodeCameraData")
    mr = N("ShaderNodeMapRange")
    nt.links.new(cam.outputs["View Distance"], mr.inputs["Value"])
    mr.inputs["From Min"].default_value = near
    mr.inputs["From Max"].default_value = far
    mix = N("ShaderNodeMix")
    mix.data_type = "FLOAT"
    nt.links.new(mr.outputs[0], mix.inputs["Factor"])
    nt.links.new(tone, mix.inputs["A"])
    mix.inputs["B"].default_value = fog
    nt.links.new(mix.outputs["Result"], em.inputs["Strength"])
    return m


def flat_render():
    s = bpy.context.scene
    s.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("w")
    s.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
