cd /root/le-dossier/bin
for q in 9; do PART=$1/2 python3 multi.py ../jobs/t24/N$q.json 2>&1 | grep -E "DONE|Error|rror:"; done
