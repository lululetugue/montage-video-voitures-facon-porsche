# renduc.sh : rendu complet, 4 processus d'un fil, reprise automatique (.ok)
cd /root/le-dossier/bin
for p in 0 1 2 3; do pgrep -f "boucle_c $p" >/dev/null || setsid nohup bash -c "for q in ${1:-C1 C2 C3 C4 C5 C6 C7 C8}; do PART=$p/4 python3 auto.py ../jobs/t26/\$q.json 2>&1 | grep -E 'DONE|rror:'; done # boucle_c $p" > ../logs/c$p.log 2>&1 < /dev/null & done; sleep 1
