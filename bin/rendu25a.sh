cd /root/le-dossier/bin
for q in A1 A2 A4 A3 A5 A6; do PART=$1/2 python3 multi.py ../jobs/t25/$q.json 2>&1 | grep -E "DONE|rror:"; done
