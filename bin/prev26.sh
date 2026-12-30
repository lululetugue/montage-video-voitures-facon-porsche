# aperçu : prev26.sh "jobs" "plans"
cd /root/le-dossier/jobs/t26; for q in $1; do echo T_$q.json; done | xargs -P3 -I{} sh -c 'python3 /root/le-dossier/bin/multi.py {} 2>&1 | grep -E "rror|line" '
for n in $2; do ffmpeg -v error -y -pattern_type glob -i "T_${n}_*.png" -vf "scale=200:-1,tile=3x1" -frames:v 1 row_$n.png; done; montage $(for n in $2; do echo row_$n.png; done) -tile 4x -geometry +4+4 sheet.jpg
