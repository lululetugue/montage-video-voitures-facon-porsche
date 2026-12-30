# attend le plan r5, relance B, monte A v3
cd /root/le-dossier; until [ $(ls jobs/2026-12-23-A/stills/r5_*.ok | wc -l) -ge 150 ]; do sleep 3; done
kill -CONT $(cat /tmp/pB); cp jobs/2026-12-23-A/final_hd.mp4 jobs/2026-12-23-A/final_v2.mp4; bash bin/fin.sh $PWD/jobs/2026-12-23-A 2>&1 | tail -6; TZ=Europe/Paris date
