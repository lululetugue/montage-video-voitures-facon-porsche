# monte.sh <jobdir> : 4 quarts en parallèle (rendus en pause) puis assemblage
set -- "$(realpath $1)"; cd $1; pkill -STOP -f multi.py
for i in 0 1 2 3; do python3 /root/le-dossier/bin/compose.py timeline.json $i 4 > q$i.log 2>&1 & P="$P $!"; done; R=0; for p in $P; do wait $p || R=1; done
pkill -CONT -f multi.py; tail -qn1 q?.log; [ $R = 0 ] || { echo MONTAGE_ECHEC; exit 1; }; bash /root/le-dossier/bin/assemble.sh $1 && echo MONTAGE_FINI
