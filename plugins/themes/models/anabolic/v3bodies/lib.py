# assemble lib.svg + anchors + final preview with anchor dots and a hospital-palette variant
import glob, json, re, sys
sys.path.insert(0, ".")
from make import STYLE
ids = ["body_fdb", "body_fdb_shirt", "shirt_shreds", "body_mm", "body_deadlift", "barbell_down", "body_deadlift_up", "barbell_up",
       "curl_upper", "curl_forearm", "body_bed", "bed", "iv", "monitor"]
syms = {i: open(f"parts/{i}.part").read() for i in ids}
an = json.load(open("parts/anchors-dbl_crab_dl_curl_bed.json"))
lib = ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">'
       f'<defs><style>{STYLE}</style>' + "".join(syms[i] for i in ids) + "</defs></svg>")
open("lib.svg", "w").write(lib)
json.dump(an, open("anchors.json", "w"), indent=1)
print("lib.svg", len(lib))
for i in ids:
    print(f"  {i:18s} {len(syms[i]):6d}")
# preview: 4 columns, anchors as dots
cells = [("body_fdb_shirt", ["body_fdb_shirt"], ""), ("body_fdb", ["body_fdb"], ""), ("body_mm", ["body_mm"], ""),
         ("curl_upper", ["curl_upper", "curl_forearm"], ""), ("curl_upper", ["curl_upper", "curl_forearm@-100"], ""),
         ("body_deadlift", ["body_deadlift", "barbell_down"], ""),
         ("body_deadlift_up", ["body_deadlift_up", "barbell_up"], ""),
         ("body_bed", ["bed", "body_bed", "iv"], "--sk0:#8e9b96;--sk1:#dfe6e2;--rim:#ffffff;--vein:#4f5d58;--veinhi:#f4f8f6"),
         ("body_bed", ["bed", "body_bed", "iv"], "")]
H, CW, out, k = 430, 380, "", 0
for key, uses, style in cells:
    x, y = (k % 5) * CW + 10, (k // 5) * (H + 30) + 10
    vb = [float(v) for v in an[key]["viewBox"].split()]
    s = min((CW - 20) / vb[2], H / vb[3])
    out += f'<g transform="translate({x} {y}) scale({s:.3f})" style="{style}">'
    for u in uses:
        rot = ""
        if "@" in u:
            u, ang = u.split("@")
            e = an["curl_forearm"]["elbow_r"]
            rot = f' transform="rotate({ang} {e[0]} {e[1]})"'
        out += f'<g{rot}><use href="#{u}" width="{vb[2]}" height="{vb[3]}"/></g>'
    for n, p in an[key].items():
        if isinstance(p, list) and len(p) == 2:
            out += f'<circle cx="{p[0]}" cy="{p[1]}" r="{2.2/s*2:.1f}" fill="#00e0ff" stroke="#000" stroke-width=".4"/>'
    out += "</g>"
    k += 1
for j, u in enumerate(("iv", "monitor")):
    out += f'<use href="#{u}" x="{1890 - 10 + 0}" y="{10 + j*230}" width="200" height="200"/>' if False else ""
W, HH = 5 * CW + 20, 2 * (H + 30) + 20
prev = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HH}" width="{W}" height="{HH}">'
        + lib[lib.index("<defs>"):lib.index("</defs>") + 7] + f'<rect width="100%" height="100%" fill="#14161d"/>{out}'
        + '<use href="#shirt_shreds" x="1530" y="480" width="200" height="100"/><use href="#monitor" x="1530" y="620" width="200" height="170"/></svg>')
open("preview.svg", "w").write(prev)
print(W, HH)
