# encodage web haute qualité (27/12 : l'ancien 1000k écrasait l'image) ; usage : web.sh <jobdir> <sortie.mp4>
ffmpeg -v error -y -i $1/final_hd.mp4 -c:v libx264 -preset slow -crf 17 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $2
ls -l $2; sha256sum $2
