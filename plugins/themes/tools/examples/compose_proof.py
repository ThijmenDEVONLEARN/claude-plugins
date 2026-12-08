import sys
# usage: python compose_proof.py bb.part out.svg   (bb.part = trace.py --id bb --height 700 output)
fig = open(sys.argv[1]).read()
# figure 486x700 units; place at right, feet near y=860
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
<style>
#pump{{transform-origin:1287px 860px;animation:pump 6s ease-in-out infinite}}
@keyframes pump{{0%,100%{{transform:scale(1)}}45%{{transform:scale(1.03,1.022)}}}}
#sweep{{animation:sweep 7s ease-in-out infinite}}
@keyframes sweep{{0%{{transform:translateX(0)}}60%,100%{{transform:translateX(1000px)}}}}
#halo{{transform-origin:1287px 420px;animation:halo 6s ease-in-out infinite}}
@keyframes halo{{0%,100%{{opacity:.75}}45%{{opacity:1}}}}
#bb-4{{animation:shine 6s ease-in-out infinite}}
@keyframes shine{{0%,100%{{opacity:.85}}45%{{opacity:1}}}}
</style>
<defs>
<radialGradient id="g1" cx="1287" cy="420" r="520" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#7a1210"/><stop offset=".45" stop-color="#3a0808" stop-opacity=".6"/><stop offset="1" stop-color="#0c0607" stop-opacity="0"/></radialGradient>
<linearGradient id="g2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".38"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="g3"><stop offset="0" stop-color="#000" stop-opacity=".8"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<clipPath id="clip"><use href="#bb-0"/></clipPath>
</defs>
<rect width="1600" height="900" fill="#0c0607"/>
<g id="halo"><rect width="1600" height="900" fill="url(#g1)"/></g>
<g stroke="#3a0d0b" stroke-width="1" opacity=".5"><path d="M0 860H1600M0 800H1600M0 740H1600"/></g>
<ellipse cx="1287" cy="862" rx="260" ry="22" fill="url(#g3)"/>
<g id="pump"><g transform="translate(1044 160)">{fig}
<g clip-path="url(#clip)"><g transform="skewX(-18)"><rect id="sweep" x="-300" y="-40" width="160" height="780" fill="url(#g2)"/></g></g>
</g></g>
</svg>'''
open(sys.argv[2], 'w').write(svg)
print(len(svg), 'chars total;', len(fig), 'figure')
