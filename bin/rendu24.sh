cd /root/le-dossier/bin
for q in 1 2 3 4 5 6; do PART=$1/2 python3 multi.py ../jobs/t24/N$q.json 2>&1 | grep -E "DONE|Error|rror:"; done
