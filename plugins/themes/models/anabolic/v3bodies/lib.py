# assemble lib.svg + anchors.json + preview (A1 head placed by the head_neck/head_h anchors, rig keyframes, curl angles)
import json, re, sys
sys.path.insert(0, ".")
from make import STYLE
ids = ["body_fdb", "body_fdb_shirt", "shirt_shreds", "podium", "body_mm", "neck_fdb", "neck_mm", "neck_bed",
       "dl_bar_far", "dl_legs", "dl_torso", "dl_bar", "dl_arms",
       "curl_upper", "curl_db", "curl_forearm", "body_bed", "bed", "iv", "monitor"]
syms = {i: open(f"parts/{i}.part").read() for i in ids}
an = json.load(open("parts/anchors-dbl_crab_dl_curl_bed.json"))
an = {k: an[k] for k in ids + ["dl_rig"]}
lib = ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">'
       f'<defs><style>{STYLE}</style>' + "".join(syms[i] for i in ids) + "</defs></svg>")
open("lib.svg", "w").write(lib)
json.dump(an, open("anchors.json", "w"), indent=1)
print("lib.svg", len(lib))
for i in ids:
    print(f"  {i:18s} {len(syms[i]):6d}")

A1 = open("../a3-chars/lib.svg").read()
heads = "".join(re.search(r'<symbol id="%s".*?</symbol>' % i, A1, re.S).group(0) for i in ("chad_head_base", "chad_head_small", "chad_head_lying"))


def head(a, which="chad_head_small", rot=0):
    x, y, w, h = a["head_box"]
    r = f' transform="rotate({rot} {a["head_neck"][0]} {a["head_neck"][1]})"' if rot else ""
    return f'<g{r} style="--x:0"><use href="#{which}" x="{x}" y="{y}" width="{w}" height="{h}"/></g>'


def u(i, vb, tr=""):
    t = f' transform="{tr}"' if tr else ""
    return f'<use href="#{i}" width="{vb[2]}" height="{vb[3]}"{t}/>'


def vbx(i):
    return [float(v) for v in an[i]["viewBox"].split()]


cells = []
for sid in ("body_fdb", "body_mm"):  # with head + podium
    vb, a = vbx(sid), an[sid]
    pw = vb[2] * 1.15
    pod = f'<use href="#podium" x="{-(pw-vb[2])/2:.1f}" y="{vb[3]-6-16*pw/240:.1f}" width="{pw:.1f}" height="{70*pw/240:.1f}"/>'
    extra = u("body_fdb_shirt", vb) if sid == "body_fdb" else ""
    cells.append((vb, u(sid, vb) + extra + head(a) + u("neck_" + sid[5:], vb) + pod, a, ""))
vb = vbx("body_fdb")
fly = an["shirt_shreds"]["fly"]
ex = "".join(f'<use href="#shred{i}" transform="translate({f["fly"][0]*.35:.0f} {f["fly"][1]*.35:.0f}) rotate({f["spin"]*.5} {f["from"][0]} {f["from"][1]})"/>'
             for i, f in enumerate(fly.values()))
cells.append((vb, u("body_fdb", vb) + head(an["body_fdb"]) + u("neck_fdb", vb) + f'<svg viewBox="0 0 {vb[2]} {vb[3]}" width="{vb[2]}" height="{vb[3]}">{ex}</svg>', {}, ""))
rig = an["dl_rig"]
vb = vbx("dl_torso")
for kk in (0, 2, 4):
    K = rig["keys"][kk]
    tor = an["dl_torso"]
    g = (u("dl_bar_far", vb, K["dl_arms+dl_bar+dl_bar_far"]) + u("dl_legs", vb, K["dl_legs"])
         + f'<g transform="{K["dl_torso"]}">' + u("dl_torso", vb) + f'<g transform="rotate({K["head_counter_rotate"]} {tor["head_neck"][0]} {tor["head_neck"][1]})">' + f'<clipPath id="hc{kk}"><path d="{tor["head_clip"]}"/></clipPath><g clip-path="url(#hc{kk})">' + head(tor) + "</g></g></g>"
         + u("dl_bar", vb, K["dl_arms+dl_bar+dl_bar_far"]) + u("dl_arms", vb, K["dl_arms+dl_bar+dl_bar_far"]))
    cells.append(([vb[0] - 40, vb[1] - 30, vb[2] + 50, vb[3] + 35], g, an["dl_torso"] if kk == 0 else {}, ""))
vb = vbx("curl_upper")
e = an["curl_forearm"]["elbow_r"]
bc = an["curl_db"]["bar_centre"]
import math
for ang in (0, -105, -130):
    t = math.radians(ang)
    dx, dy = bc[0] - e[0], bc[1] - e[1]
    nx, ny = e[0] + dx * math.cos(t) - dy * math.sin(t), e[1] + dx * math.sin(t) + dy * math.cos(t)
    g = u("curl_upper", vb) + u("curl_db", vb, f"translate({nx-bc[0]:.1f} {ny-bc[1]:.1f})") + u("curl_forearm", vb, f"rotate({ang} {e[0]} {e[1]})")
    cells.append((vb, g, an["curl_forearm"] if ang == 0 else {}, ""))
vb = vbx("body_bed")
for st in ("", "--sk0:#8e9b96;--sk1:#dfe6e2;--rim:#ffffff;--vein:#4f5d58;--veinhi:#f4f8f6"):
    cells.append((vb, u("bed", vb) + u("body_bed", vb) + head(an["body_bed"], "chad_head_lying") + u("neck_bed", vb) + u("iv", vb), an["body_bed"], st))

H, CW, out = 430, 330, ""
for k, (vb, g, a, st) in enumerate(cells):
    x, y = (k % 6) * CW + 10, (k // 6) * (H + 20) + 10
    s = min((CW - 20) / vb[2], H / vb[3])
    out += f'<g transform="translate({x} {y}) scale({s:.3f}) translate({-vb[0]} {-vb[1]})" style="{st}">{g}'
    for n, p in a.items():
        if isinstance(p, list) and len(p) == 2 and not isinstance(p[0], list):
            out += f'<circle cx="{p[0]}" cy="{p[1]}" r="{3/s:.1f}" fill="#00e0ff" stroke="#000" stroke-width=".4"/>'
    out += "</g>"
W, HH = 6 * CW + 20, 2 * (H + 20) + 20
prev = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HH}" width="{W}" height="{HH}">'
        + lib[lib.index("<defs>"):lib.index("</defs>")] + heads + '<style>[fill="#efe6dc"]{fill:#e2b391}[fill="#b9a697"]{fill:#b8835f}[fill="#6a5850"]{fill:#8c5a45}</style>' + "</defs>"
        + f'<rect width="100%" height="100%" fill="#14161d"/>{out}'
        + f'<use href="#monitor" x="{W-200}" y="{HH-180}" width="180" height="154"/></svg>')
open("preview.svg", "w").write(prev)
print(W, HH)
