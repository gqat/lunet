#!/usr/bin/env bash
cd "$(dirname "$0")/.."; KB="${KICAD_BIN:-/c/Program Files/KiCad/10.0/bin}"; mkdir -p build
"$KB/kicad-cli" sch erc --severity-all --format json -o build/erc.json hardware/lunet.kicad_sch >/dev/null &
"$KB/kicad-cli" pcb drc --severity-all --schematic-parity --format json -o build/drc.json hardware/lunet.kicad_pcb >/dev/null & wait
"${PY:-python}" - <<'P'
import json,collections,sys
C=collections.Counter
e=json.load(open('build/erc.json')); d=json.load(open('build/drc.json'))
v=[x for s in e['sheets'] for x in s['violations']]
print('ERC',C(x['type'] for x in v)); 
for k in ('violations','schematic_parity','unconnected_items'): print('DRC',k,dict(C((x['severity'],x['type']) for x in d[k])))
s=C()
for x in d['violations']:
    s[x['type']]+=1
    if s[x['type']]<=3: print('  ',x['type'],[(i['description'][:60],i['pos']) for i in x['items']])
sys.exit(bool(v or any(d[k] for k in ('violations','schematic_parity','unconnected_items'))))
P
R=$?; "${KICAD_PY:-$KB/python}" tools/check_fit.py || R=1; exit $R
