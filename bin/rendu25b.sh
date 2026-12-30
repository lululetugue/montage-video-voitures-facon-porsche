cd /root/le-dossier/bin
for q in B1 B2 B4 B5 B3; do PART=$1/2 python3 multi.py ../jobs/t25/$q.json 2>&1 | grep -E "DONE|rror:"; done
