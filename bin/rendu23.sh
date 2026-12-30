cd /root/le-dossier/jobs/t23
for v in A B; do for k in 0 1; do (for j in $v?.json; do PART=$k/2 python3 /root/le-dossier/bin/multi.py $j; done > /tmp/m_$v$k.log 2>&1) & done; wait; touch /tmp/m_fini_$v; done
