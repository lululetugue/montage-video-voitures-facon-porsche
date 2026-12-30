# vrais sons de moteur (Freesound) -> sfx/. usage : sons_reels.sh <dossier des flac nommés par numéro Freesound>
S=$1; X=/root/le-dossier/sfx
c(){ ffmpeg -v error -y -ss $2 -t $3 -i $S/$1.flac -af "highpass=f=45,equalizer=f=900:t=o:w=1.5:g=3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=6dB,afade=t=in:d=0.06,afade=t=out:st=$6:d=$5,loudnorm=I=-14:TP=-1.5:LRA=7" -ar 48000 -ac 1 $X/$4.wav; }
c 415276 0.85 6.2 m3_depart 0.6 5.6 &
c 415276 5.6 5.2 m3_vitesses 0.6 4.6 &
c 343369 12.3 5.0 m3_accel 0.7 4.3 &
c 241083 4.0 3.6 f360_gaz 0.5 3.1 &
c 241083 14.3 3.0 f360_gaz2 0.5 2.5 &
c 265992 6.3 5.2 nurburg 1.0 4.2 &
c 21741 0 3.4 z3_start 0.7 2.7 &
wait
