cd /root/le-dossier
pgrep -f "rendu26.sh 0" >/dev/null || setsid nohup bash bin/rendu26.sh 0 "B1 B2 B3 B4 B5 B6 B7 B8 B9 B10" > logs/r26b0.log 2>&1 < /dev/null &
pgrep -f "rendu26.sh 1" >/dev/null || setsid nohup bash bin/rendu26.sh 1 "B1 B2 B3 B4 B5 B6 B7 B8 B9 B10" > logs/r26b1.log 2>&1 < /dev/null &
sleep 1
