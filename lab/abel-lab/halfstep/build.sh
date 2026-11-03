#!/usr/bin/env bash
# Build halfstep.html: page.html with the lab's ζ and real cores (from ../index.html) and engine.js spliced in.
set -euo pipefail
cd "$(dirname "$0")"
python3 - <<'EOF'
h = open('../index.html', encoding='utf8').read()
blk = lambda a, b: h.split(a)[1].split(b)[0]
cores = '/*ZETA-START*/' + blk('/*ZETA-START*/', '/*ZETA-END*/') + '/*ZETA-END*/\n' \
      + '/*CORE-START*/' + blk('/*CORE-START*/', '/*CORE-END*/') + '/*CORE-END*/\n'
eng = open('engine.js', encoding='utf8').read()
eng = eng.split('/*ENGINE-START*/')[1].split('/*ENGINE-END*/')[0]
page = open('page.html', encoding='utf8').read()
out = page.replace('/*@@CORES@@*/', cores + 'const ENGINE = ' + eng.strip().removeprefix('const Engine = ').rstrip(';') + ';\n')
open('halfstep.html', 'w', encoding='utf8').write(out)
print('halfstep.html', len(out) // 1024, 'KB')
EOF
