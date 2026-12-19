# Fiesta365 — Guide de style des illustrations de fêtes

Une illustration par fête, qui sert de héros plein écran à la page de la fête.
Elle doit donner envie d'y être : on montre **le moment le plus fort** (celui du
`brief_visuel.moment`), vu par un spectateur bien placé, dans une lumière belle et crédible.

Référence d'esprit : les affiches de voyage des années 1930 (Roger Broders, PLM)
revues en peinture numérique contemporaine. Une image lumineuse et construite, réaliste dans la
lumière et les volumes, simplifiée dans les détails. Ni clip-art, ni dessin vectoriel enfantin, ni « flat design ».

---

## 1. Format (non négociable)

| Règle | Valeur |
|---|---|
| Fichier | `public/illustrations/<slug>.svg`, SVG autonome |
| Racine | `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice">` |
| Images | aucune image externe ni `<image>` base64, aucune police, aucun script |
| Texte | **aucun texte** dans l'image (ni titre, ni lettres sur banderoles : faire des motifs) |
| Poids | < 300 Ko (viser 80–200 Ko) ; arrondir les coordonnées à 1 décimale maximum |
| Accessibilité | `<title>` = description courte de la scène en français (ce n'est pas du texte affiché) |

### Zones de cadrage (important : la page recadre l'image)
Le héros est affiché en `object-fit: cover`, du format 16:10 au format portrait de téléphone.

- **Zone sûre centrale** : x 500 → 1100 (600 px de large), y 150 → 850. Le point focal
  (personnage principal, feu, char, lanterne maîtresse…) y est **entièrement**.
- **Bas de l'image (y 650 → 1000)** : le titre de la page se pose dessus avec un dégradé sombre.
  Y mettre des éléments sombres et peu détaillés (foule en silhouette, sol, eau sombre), jamais le point focal.
- **Coins** : ils seront assombris par la vignette ; ne rien y mettre d'important.
- Remplir les bords gauche et droit (x 0 → 500 et 1100 → 1600) avec du décor qui prolonge la scène :
  sur grand écran tout se voit, aucun vide.

---

## 2. Style pictural

1. **4 à 6 plans de profondeur**, de l'arrière vers l'avant :
   ciel → lointain (montagnes, skyline, mer) → plan moyen (architecture, arbres) → scène principale →
   premier plan (foule en silhouette, branches, bord de toit, cordons de fanions en amorce).
2. **Perspective atmosphérique** : plus un plan est loin, plus il est clair, désaturé et proche de la couleur
   du ciel (opacité et mélange avec la couleur d'horizon). Le premier plan est le plus sombre et le plus contrasté.
3. **Une seule source de lumière** (soleil bas, feu, lanternes, lune) choisie d'après `heure_lumiere`.
   Tout s'y rapporte : côté éclairé chaud et clair, côté ombre froid et sombre, ombres portées
   dans la direction opposée, reflets sur l'eau et le sol mouillé sous la source.
   Les sources secondaires (bougies, lampions) ne font que des halos locaux.
4. **Aplats + dégradés** : chaque grande forme reçoit un dégradé à 2 ou 3 arrêts (ciel, eau, peau,
   tissus, murs). Pas de forme unie plate sur plus de ~10 % de l'image.
5. **Lueurs** : feu, lanternes, bougies, feux d'artifice → noyau clair + halo `feGaussianBlur`
   + éventuellement `mix-blend-mode: screen`.
6. **Grain** léger sur toute l'image (feTurbulence), opacité 0,06–0,12 : il « peint » les aplats.
7. **Foules** : silhouettes détaillées, jamais des rectangles ou des ronds alignés. Têtes, cous, épaules,
   coiffes (chapeaux, turbans, voiles, couronnes de fleurs selon la culture), bras levés, enfants sur les épaules,
   drapeaux, bougies tenues. Variation d'échelle (0,8–1,2), de teinte et de hauteur ; 2 ou 3 rangs,
   le plus proche le plus grand et le plus sombre. Liseré de lumière (rim light) sur les bords tournés vers la source.
8. **Personnages principaux** : vus de 3/4 dos ou de profil, visage non détaillé (une forme de visage
   éclairée, pas d'yeux ni de bouche dessinés). La gestuelle raconte (danse, porter, allumer, lancer).
9. **Justesse culturelle** : costumes, coiffes, instruments, architecture, végétation, objets rituels
   conformes au brief (`elements`) et au lieu réel. Respecter le `eviter` du brief à la lettre.
   Pas de cliché générique (sombrero partout, palmier hors climat, dragon chinois pour toute l'Asie…).
   Une scène religieuse est montrée avec dignité : pas de caricature, pas de personnage sacré au visage détaillé.
10. **Palette** : celle du brief (`palette`, 4–6 couleurs). Une dominante (60 %), une secondaire (30 %),
    un accent lumineux (10 %) réservé au point focal. Les noirs sont colorés (bleu nuit, brun, prune), jamais `#000`.

---

## 3. Structure de fichier recommandée

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice">
  <title>Procession aux flambeaux sous la neige, place de la basilique</title>
  <defs> <!-- dégradés, filtres, symboles de silhouettes --> </defs>
  <g id="ciel">…</g>
  <g id="lointain">…</g>
  <g id="plan-moyen">…</g>
  <g id="scene">…</g>      <!-- point focal -->
  <g id="lumieres">…</g>   <!-- halos, reflets -->
  <g id="premier-plan">…</g>
  <rect id="brume" …/>
  <rect id="grain" …/>
  <rect id="vignette" …/>
</svg>
```

Nommer les ids en minuscules préfixés du slug si plusieurs SVG risquent d'être inlinés dans la même page
(ex. `id="yalda-ciel"`) — la page n'en inline qu'un, mais c'est plus sûr.

---

## 4. Techniques SVG (exemples prêts à adapter)

### 4.1 Ciel en dégradé à 3 arrêts + soleil bas
```svg
<linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0"   stop-color="#1E2A5A"/>   <!-- zénith -->
  <stop offset=".55" stop-color="#B8306E"/>   <!-- milieu -->
  <stop offset="1"   stop-color="#F4B860"/>   <!-- horizon, côté soleil -->
</linearGradient>
<radialGradient id="soleil" cx="0.62" cy="0.58" r="0.45">
  <stop offset="0"   stop-color="#FFF1C9" stop-opacity="1"/>
  <stop offset=".25" stop-color="#F4B860" stop-opacity=".55"/>
  <stop offset="1"   stop-color="#F4B860" stop-opacity="0"/>
</radialGradient>
<!-- usage -->
<rect width="1600" height="1000" fill="url(#ciel)"/>
<rect width="1600" height="1000" fill="url(#soleil)"/>
```

### 4.2 Halo de lanterne / de feu
```svg
<filter id="halo" x="-100%" y="-100%" width="300%" height="300%">
  <feGaussianBlur stdDeviation="18"/>
</filter>
<radialGradient id="flamme" cx=".5" cy=".6" r=".5">
  <stop offset="0" stop-color="#FFF6D8"/><stop offset=".5" stop-color="#FFB347"/><stop offset="1" stop-color="#D9481C"/>
</radialGradient>
<g id="lanterne">
  <circle r="46" fill="#FFB347" opacity=".55" filter="url(#halo)" style="mix-blend-mode:screen"/>
  <ellipse rx="14" ry="18" fill="url(#flamme)"/>
</g>
```
Pour un brasier : 3 couches de flammes (rouge sombre, orange, jaune pâle) en `path` aux bords
irréguliers, la plus claire au centre ; un grand halo flou dessous ; quelques étincelles (petits cercles
`#FFE6A0` d'opacité variable) qui montent.

### 4.3 Foule en silhouettes avec `<symbol>` et `<use>`
Dessiner 3 à 5 silhouettes différentes (homme, femme voilée ou coiffée, enfant sur épaules, bras levé,
porteur de bougie), puis les répéter avec translation, échelle et miroir.
```svg
<symbol id="p1" viewBox="-30 -120 60 120" overflow="visible">
  <!-- tête, cou, épaules, buste : une seule forme organique -->
  <path d="M0-118c9 0 15 7 15 16s-5 15-10 17l2 6c14 3 24 9 27 20l6 59H-30l6-59c3-11 13-17 27-20l2-6c-5-2-10-8-10-17s6-16 15-16z"/>
</symbol>
<symbol id="p2" viewBox="-30 -150 60 150" overflow="visible">
  <!-- bras levé tenant un flambeau -->
  <path d="M0-112c8 0 14 6 14 15s-5 14-9 16l2 6c12 3 21 8 25 18l-2 57H-30l3-57c2-7 7-12 14-15l-5-62 6-1 8 55 3-1 2-6c-5-2-9-8-9-16 0-9 6-15 14-15z"/>
</symbol>
<g id="foule-rang-1" fill="#1A1430">
  <use href="#p1" x="80"  y="1000" transform="scale(1)"/>
  <use href="#p2" x="140" y="1004"/>
  <use href="#p1" transform="translate(205 1000) scale(-1.1 1.1)"/>
  <!-- … jusqu'à x=1600, pas irrégulier de 45 à 75 px -->
</g>
<!-- rim light : même rang décalé de 2 px vers la source, couleur chaude, sous le rang principal -->
<use href="#foule-rang-1" x="-2" y="-2" fill="#F4B860" opacity=".6"/>
```
Astuce : le `fill` du `<g>` est hérité par les `<use>` si les `path` des symboles n'ont pas de `fill` propre.
Varier l'échelle **et** la hauteur (`y` ± 6 px) pour casser l'alignement ; ajouter quelques éléments isolés
qui dépassent (drapeau, enfant sur épaules, téléphone levé interdit : on reste intemporel).

### 4.4 Brume et perspective atmosphérique
```svg
<linearGradient id="brume" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0"   stop-color="#F4B860" stop-opacity="0"/>
  <stop offset=".6"  stop-color="#F4B860" stop-opacity=".35"/>
  <stop offset="1"   stop-color="#F4B860" stop-opacity="0"/>
</linearGradient>
<!-- poser entre le lointain et le plan moyen -->
<rect y="420" width="1600" height="260" fill="url(#brume)"/>
```
Pour la fumée (encens, poudre colorée, feu) : quelques `ellipse` claires floutées (`stdDeviation` 25–40)
d'opacité 0,15–0,3, superposées.

### 4.5 Grain de peinture
```svg
<filter id="grain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch" result="n"/>
  <feColorMatrix type="saturate" values="0"/>
  <feComposite in2="SourceGraphic" operator="in"/>
</filter>
<rect width="1600" height="1000" fill="#fff" filter="url(#grain)" opacity=".08" style="mix-blend-mode:overlay"/>
```

### 4.6 Vignette
```svg
<radialGradient id="vignette" cx=".5" cy=".45" r=".75">
  <stop offset=".55" stop-color="#0B0A1A" stop-opacity="0"/>
  <stop offset="1"   stop-color="#0B0A1A" stop-opacity=".55"/>
</radialGradient>
<rect width="1600" height="1000" fill="url(#vignette)"/>
```

### 4.7 Reflets sur l'eau
Dupliquer la forme éclairée avec `transform="translate(0 2*yEau) scale(1 -1)"`, opacité 0,35,
puis la couvrir de fines bandes horizontales (`rect` de 1–3 px de haut, couleur de l'eau, opacité 0,5)
pour l'effet de rides. Le reflet de la source est une colonne verticale de traits lumineux.

### 4.8 Tissus et peau
- Tissu : dégradé linéaire orienté perpendiculairement aux plis, 3 arrêts (ombre / ton / lumière),
  et 2–4 `path` de plis plus sombres d'opacité 0,3.
- Peau : dégradé radial décentré vers la source, ton chaud côté lumière, ton plus rouge/brun côté ombre.
  Représenter fidèlement la carnation des populations concernées.

---

## 5. Composition

- Choisir **un seul instant** et un point de vue (spectateur dans la foule, balcon, rive en face).
- Règle des tiers ou diagonale forte ; le point focal est la zone la plus claire **et** la plus contrastée.
- Lignes directrices (rue, cordon de lanternes, rive, procession) qui convergent vers le point focal.
- Échelle humaine lisible : on comprend en une seconde ce qui se passe et où l'on est.
- Le décor dit le lieu (silhouette d'un monument, montagne, végétation, architecture locale) sans carte postale forcée.

---

## 6. Checklist de qualité (à vérifier avant de rendre)

- [ ] `viewBox="0 0 1600 1000"`, aucun `<image>`, aucun `<text>`, aucune URL externe, < 300 Ko.
- [ ] Vu **à 400 px de large** (vignette, téléphone) : on reconnaît la fête et le point focal en une seconde.
- [ ] Vu **en plein écran** : pas de zone vide, pas de forme plate géante, détails suffisants sur les bords.
- [ ] Point focal dans la zone sûre centrale, bas d'image sombre et calme pour le titre.
- [ ] 4 à 6 plans, perspective atmosphérique visible (le lointain est pâle).
- [ ] Une seule source de lumière ; ombres, liserés et reflets cohérents avec elle.
- [ ] Halos flous sur toutes les sources lumineuses ; grain présent mais discret ; vignette.
- [ ] Foule variée (silhouettes, tailles, coiffes), aucune répétition visible à l'œil.
- [ ] Costumes, objets, architecture, végétation conformes au brief et au lieu ; rien de la liste `eviter`.
- [ ] Personnes représentées avec dignité ; carnations justes ; pas de visage détaillé.
- [ ] Palette du brief respectée, accent réservé au point focal, pas de noir pur.
- [ ] Le SVG s'ouvre sans erreur dans Chromium (test Playwright : capture 1600×1000 et 400×250).
