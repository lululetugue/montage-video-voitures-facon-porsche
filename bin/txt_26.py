import sys
sk='sketchfab.com/3d-models/'
MU='« 2024 Ford Mustang GT » par homicivan53, '+sk+'2024-ford-mustang-gt-e28d4606eccc4e168950a00ae4010d85'
SA='« 2000 Dacia Sandero » par tonielpro520, '+sk+'2000-dacia-sandero-313c05fa917f451eae848dd361404a85'
F1='« Formula 1 Car » par spsvision, '+sk+'formula-1-car-e89589184eac42c08028db5cba3f6499'
GA="« Gavel 3D Model | Judge's Auction Prop | Hammer » par neelamdevi, "+sk+'gavel-3d-model-judges-auction-prop-hammer-0e80fda58290484e95cdc18c2e7d9c1a'
HO='« Traveling Businessman fbx » par muntashir_al_abid, '+sk+'traveling-businessman-fbx-a42d8857681243559041b2b74af72206'
CR=lambda m,s:'Illustration 3D (rendus modifiés, scène reconstituée, modèles illustratifs) : '+' ; '.join(m)+'. Licence CC BY 4.0 : creativecommons.org/licenses/by/4.0. Voix de synthèse Piper / SIWIS (CC BY 4.0). Sources : '+s+'.'
V=dict(
 a=('2026-12-26-le-dossier-a-mustang-malus','A (12:30) : LA MUSTANG DONT LA TAXE COÛTE PLUS CHER QUE LA VOITURE','aversion à la perte (tu paies 2,5 voitures, tu en as une).',
  "La taxe coûte plus cher que la voiture. 🚗💸 Une Ford Mustang GT neuve : environ 60 000 €. Le malus CO2 au 1er janvier 2027 : jusqu'à 90 000 €, contre 80 000 € en 2026. Et c'est la date de première immatriculation qui compte, pas la date de commande. En 2027, le malus démarre dès 103 g de CO2/km. En Allemagne : 0 € de malus à l'achat (une taxe annuelle existe, et une voiture importée puis immatriculée en France paie le malus). Normal ou abusé ? 👇",
  CR([MU,SA],"Code des impositions sur les biens et services (art. L421-62), Caroom, Motorsactu, automobile-sportive.com, L'Argus. Prix catalogue indicatifs 2026"),'#voiture #mustang #malus #taxe #automobile #ledossier',
  'La taxe coûte plus cher que la voiture 😳 #shorts'),
 b=('2026-12-26-le-dossier-b-f1-9-millions','B (19:00) : LA F1 À 9 MILLIONS LIVRÉE EN 2029','aversion à la perte (tu paies 9 millions, tu repars à pied).',
  "Il a payé 9 millions de dollars… et il est reparti à pied. 🏎️💸 Le 9 décembre 2026 à Abou Dabi, la McLaren F1 de 2027 s'est vendue 9 005 000 $ aux enchères, avant d'être construite. L'acheteur choisit la voiture de Norris ou de Piastri, elle court la saison, et il la reçoit fin 2029, le temps de protéger les secrets techniques. Celle de 2026 était partie à 11,48 millions. Toi, tu paierais pour attendre 3 ans ? 👇",
  CR([F1,GA,HO],"RM Sotheby's, Motorsport.com, Formula1.com, PlanetF1"),'#f1 #mclaren #formule1 #voiture #encheres #ledossier',
  'Il paie 9 millions… et repart à pied 🤯 #shorts'))
def ecrire(k,panel):
  n,h,f,t,c,g,y=V[k]
  open('/home/user/le-dossier-pub/%s.txt'%n,'w').write(f"LE DOSSIER 26/12/2026 {h}\nFormule d'accroche : {f}\nSFX : whoosh/pop/boom/impact/riser (sfx.json). Voix : Piper (secours, crédit Speko vide).\n\nTIKTOK / INSTAGRAM\n{t}\n{c}\n{g}\n\nYOUTUBE : TITRE\n{y}\n\nYOUTUBE : DESCRIPTION\n{t}\n{c}\n#shorts {g}\n\nPANEL : {panel}\n")
V['c']=('2026-12-26-le-dossier-b-supra-mk4','B (19:00) : TOYOTA SUPRA MK4, FICHE VOITURE (format Porsche)','aversion à la perte (ne la défie jamais, tu vas perdre).',
  "Ne la défie jamais au feu rouge. 🚦 Toyota Supra MK4, 1993 : 330 ch en Europe, « 280 » au Japon (la limite fixée entre constructeurs), bridée à 250 km/h. Son secret : le 2JZ-GTE, un six en ligne 3 litres biturbo, bloc en fonte. Bien préparé, avec un gros turbo, il dépasse les 1 000 ch. Une Supra de 1993 ou une supercar neuve ? 👇",
  CR(['« toyota supra mk4 » par xray_collection, '+sk+'toyota-supra-mk4-d6f1ad4b22214abfaea1e59f98409f57','« Toyota 2JZ GTE Engine [FREE] » par autoNgraphic, '+sk+'toyota-2jz-gte-engine-free-7ebc9741434540c4831453066d7ae057 (avec « HKS Mushroom Filter » par reitaxac, '+sk+'hks-mushroom-filter-2de170b9d33b46a99e3f0fa00fb94d71)','« Lamborghini Temerario » par AnatolianStudios, '+sk+'lamborghini-temerario-4b848fdaca2d44c29d961428e40d0ca2'],"Toyota UK (archive presse Supra), Car Throttle, HP Academy, Auto Bild"),'#supra #2jz #toyota #voiture #jdm #ledossier',
  'Ne défie JAMAIS cette voiture 🚦 #shorts')
if __name__=='__main__':
  ecrire(sys.argv[1],sys.argv[2])
  for k in V: print(k,len(V[k][3]+V[k][4]+V[k][5]))
