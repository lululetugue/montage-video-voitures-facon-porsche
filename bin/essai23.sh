cd /root/le-dossier/jobs/t23; ls ${1:-??}_t.json | xargs -P 3 -I{} sh -c 'timeout 240 python3 /root/le-dossier/bin/multi.py {} 2>&1 | grep -E "Error|error|DIM" | head -4'
ffmpeg -v error -y -pattern_type glob -i 'p_*.png' -vf "scale=270:480,tile=11x4" -frames:v 1 /tmp/claude-0/s/406947109889/scratchpad/m.png; ls p_*.png | tr '\n' ' '
