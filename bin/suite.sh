# lance F1 quand les processus de rendu en cours sont finis
while pgrep -f "auto.py ../jobs/t26/F[23]" >/dev/null; do sleep 2; done; sleep 3; bash /root/le-dossier/bin/renduc.sh "F1"
