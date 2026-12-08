# MARBLE TORSO for scene 4: the same SDF figure as head.py, VIEW=t (jaw underside to a cut
# waist on a plinth). Run: $PY tools/render.py torso.py --out r
import os
os.environ["VIEW"] = "t"
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "head.py")).read(), "head.py", "exec"))
