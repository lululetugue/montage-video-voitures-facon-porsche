# prevc.sh "C1 C2 …" : aperçu (3 images par plan) -> jobs/t26/sheetc.jpg
cd /root/le-dossier/bin; python3 jobs_26c.py; mkdir -p ../jobs/t26/prev; rm -f ../jobs/t26/prev/c*.png
echo $1 | tr ' ' '\n' | xargs -P4 -I{} sh -c 'timeout 280 python3 auto.py ../jobs/t26/T_{}.json 2>&1 | grep -E "DONE|rror|line " > ../logs/T_{}.log'; grep -h rror ../logs/T_C*.log | head
cd ../jobs/t26/prev; montage $(ls c*.png | sort -V) -tile 12x -geometry 240x+2+2 ../sheetc.jpg
