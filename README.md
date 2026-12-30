# montage-video-voitures-facon-porsche

Vidéos verticales (1080×1920, 60 i/s) de voitures en 3D : présentation, portes, capot, moteur sorti, avec voix, sous-titres et bruitages.

## Dossiers
- `bin/` : scripts (rendu, montage, son, voix)
- `csl/`, `gtr/` : réglages de scène par voiture
- `jobs/<date>-<A|B>/` : script, timeline et légendes de chaque vidéo
- `sfx/`, `assets/` : bruitages, polices, cartes

- `ROUTINE_QUOTIDIENNE.md`, `historique_le_dossier.md` : méthode et vidéos déjà faites (identifiants de comptes masqués)

## Chaîne de fabrication
1. `bin/prep_*.py` : prépare le modèle 3D (portes, capot, roues séparés)
2. `bin/jobs_*.py` : liste des plans et caméras
3. `bin/auto.py` : rendu Blender (`LD_BASE` = dossier de travail)
4. `bin/voix_clone2.py` puis `bin/voix_monte2.py` : voix
5. `bin/tl_*.py` : timeline (titres, sous-titres, sons)
6. `bin/monte.sh <job>` : montage, puis `bin/web.sh` pour la version à publier

Les scripts attendent le dossier de travail dans `/root/le-dossier`.

## Non inclus
Modèles 3D, voix de référence, musique, images calculées et vidéos finies. Dernière vidéo (BMW M3 CSL), modèles CC BY 4.0 :
- [BMW M3 E46 CSL](https://sketchfab.com/3d-models/bmw-m3-e46-csl-602369fdf95b4b70bc8e2485e4fdc8d3), par niev → `models/602369fdf95b4b70bc8e2485e4fdc8d3/model.glb`
- [BMW M3 S54 Piston](https://sketchfab.com/3d-models/bmw-m3-s54-piston-e2f54827ddfd435f9f60a5d371017638), par altrous → `models/e2f54827ddfd435f9f60a5d371017638/model.glb`
- [360_ Modena 1to 1](https://sketchfab.com/3d-models/360--modena-1to-1-0b498beb338447e9aee41f8f22a3c516), par bunnamchai.bu1, CC BY 4.0 : carrosserie de `models/f360/model.glb`, modifiée (peinture, vitres, feux, roues ajoutés par `bin/prep_f360.py`)

## Vrais sons de moteur (`sfx/`, extraits modifiés par `bin/sons_reels.sh`, source freesound.org)
- `m3_depart`, `m3_vitesses` : [BMWM3 01](https://freesound.org/s/415276/), ikbenraar, CC BY 4.0
- `m3_accel` : [M3 accelerate](https://freesound.org/s/343369/), ccdff2, CC BY 3.0
- `z3_start` : [car-start](https://freesound.org/s/21741/), Erdie, CC BY 4.0
- `f360_gaz`, `f360_gaz2` : [Ferrari 360 Spider - engine sound](https://freesound.org/s/241083/), PritzProductions, CC0
- `nurburg` : [single racing car passing by @ Nuerburg Ring](https://freesound.org/s/265992/), csmitty, CC0
