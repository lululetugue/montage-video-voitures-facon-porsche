cd /root/le-dossier/jobs/2026-12-25-A; C=/root/le-dossier/bin/compose.py
python3 $C timeline.json 1 4 > p1.log 2>&1 &
until [ $(ls stills/a7_*.ok | wc -l) -ge 50 ]; do sleep 3; done
python3 $C timeline.json 2 4 > p2.log 2>&1 &
until [ $(ls stills/a11_*.ok | wc -l) -ge 54 ]; do sleep 3; done
python3 $C timeline.json 3 4 > p3.log 2>&1 &
wait; echo FINI > suite.done
