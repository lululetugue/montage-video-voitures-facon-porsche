cd /root/le-dossier/bin; for k in 0 1; do bash rendu26.sh $k "$1" > ../logs/ret$k.log 2>&1 & done; wait; pkill -CONT -f "multi.py ../jobs"; echo FIN >> ../logs/ret0.log
