# render poses: shade (+anchors, veins) and id passes in parallel
cd /tmp/claude-0/s/043917509924/scratchpad/a3-bodies; PY=../bl/bin/python; B=/home/user/claude-plugins/plugins/themes/models/anabolic/body3.py
for p in "$@"; do (POSE=$p PASS=shade ANCH=r/$p.json VEINS=r/$p-veins.json $PY rend.py $B r/$p.png >/dev/null 2>r/$p.err || echo FAIL $p; POSE=$p PASS=id NAMES=r/$p.names $PY rend.py $B r/$p-id.png >/dev/null 2>>r/$p.err || echo FAIL $p) & done; wait
