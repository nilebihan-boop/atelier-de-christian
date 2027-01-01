# L'atelier de Christian

144 projets de tournage et de menuiserie, avec plans cotés, débit à la scie à ruban, bois à acheter et pas à pas.

Page en ligne : https://nilebihan-boop.github.io/atelier-de-christian/

## Ce qu'il y a ici

| Fichier | Contenu |
| --- | --- |
| `index.html` | Le logiciel : une seule page, à ouvrir dans un navigateur |
| `cahier-atelier-144-projets.pdf` | Le cahier complet, 1074 pages A4, avec le carnet de réglage |
| `carnet-reglage-machines.pdf` | Régler les machines, sécher et débiter le bois, 18 pages A4 |
| `guide-aide.pdf` | Le mode d'emploi de la page, 8 pages A4 |
| `fiches/` | Les 144 fiches PDF séparées, pour imprimer seulement les utiles |
| `fabrication/` | Les fichiers qui servent à construire et à contrôler la page |

## Utiliser la page

Télécharger `index.html`, puis l'ouvrir. Il faut une connexion internet : la 3D et la création des PDF chargent deux bibliothèques en ligne.

Ouverte de cette façon, la page garde les réglages sur l'appareil seulement. « Enregistrer une copie » et « Reprendre une copie » servent à passer d'un appareil à l'autre.

Changer une cote dans le tableau adapte les autres pièces, le plan, le débit, le bois à acheter et les étapes.

## À savoir avant de couper

Les cotes sont calculées, aucune pièce n'a été fabriquée. Relire le plan et faire un montage à blanc avant de coller.

## Modifier la page

Ne pas modifier `index.html` à la main : il est reconstruit à partir de `fabrication/`.

```bash
cd fabrication
npm install
bash faire.sh
```

- `v5.html` : la page de base, avec les projets et les textes.
- `v6a.py` : cotes réglables et corrections de chaque projet.
- `v6b.py` : calcul en cascade et chaînes de cotes.
- `v6c.py` : mise en page des fiches PDF.
- `v6d.py` et `rayon.js` : réglages du tour Coronet Envoy et de la scie à ruban Sabre-300 (limites, vitesses, lames, prises).
- `v6e.py` et `guide.js` : carnet de réglage, calculettes et rappels dans les étapes, d'après les notices Record Power.
- `v6f.py` et `bois.js` : humidité visée, retrait par essence et fiches de séchage (chiffres du CIRAD, de la FNB et de The Wood Database).
- `v6g.py` et `brut.js` : onglets de la page, et taille du bois brut selon qu'il est sec, séché à l'air ou frais de sciage.
- `v6h.py` et `ordre.js` : ordre de construction, PDF pas à pas détaillé, liste des cotes modifiées, lames et rabotage réglables.
- `v6i.py`, `parc.js` et `fiches2.js` : raboteuse, scies, perceuse et ponceuse de l'atelier, essence troène.
- `v6j.py`, `bornes.js` et `aide.js` : mini et maxi de chaque cote d'après les machines, et aide interactive.
- `v6k.py` et `mors.js` : mandrin Victory, inserts VersaLock, mors de 100 mm et plateau Mega.
- `v6l.py` et `plus4.js` : douze projets de plus, choisis pour les machines et les mors de l'atelier.
- `v6m.py` et `plus5.js` : douze autres projets, dont le portemanteau, le tréteau et le trusquin.
- `v6n.py` et `plus6.js` : douze jouets et le thème « Jouets ».
- `v6o.py` et `plus7.js` : douze jeux de société avec leur règle, et le tracé des cases sur les plans.
- `v6p.py` et `plus8.js` : douze autres jeux (108 projets).
- `v6q.py` : contreplaqué, acheté à l'épaisseur et jamais raboté.
- `v6r.py` et `plus9.js` : douze projets pour le jardin, l'atelier, la cuisine et la maison (120 projets).
- `v6s.py` : PDF pour tous. Avec le lien public, bouton vers la fiche déjà prête, ou vers GitHub Pages quand les cotes sont modifiées.
- `v6t.py` et `plus10.js` : douze projets de plus, dont beaucoup de tournage (132 projets).
- `v6u.py` et `plus11.js` : douze autres projets, pour tous les thèmes sauf les jeux (144 projets).
- `ray.js` : liste la courbe la plus serrée de chaque pièce.
- `g6.js` : contrôle des cotes et des assemblages.
- `t5.js` à `t18.js` : essais dans un navigateur (Playwright). `node t6.js 0 1` crée le carnet de réglage et les 144 fiches dans `fabrication/pdf/`.
- `cahier.py` : assemble ces fiches dans le cahier (Python, avec `pypdf`, `reportlab` et `pillow`).
