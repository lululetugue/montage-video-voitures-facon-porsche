cd /root/le-dossier/bin
for q in $2; do PART=$1/2 python3 multi.py ../jobs/t26/$q.json 2>&1 | grep -E "DONE|rror:"; done
