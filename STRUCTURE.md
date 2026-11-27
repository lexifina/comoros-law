# Structure du dépôt (Comores)

Arborescence par type de texte puis par année, au plus 1 000 entrées par dossier, noms en français (langue de
publication des textes). Un fichier par article ; un commit par version, daté à midi (Indian/Comoro, UTC+3) du jour
d'entrée en vigueur retenu, avec les trailers `In-force` et `In-force-evidence`.

| Dossier | Contenu |
| --- | --- |
| `constitution/` | la Constitution de l'Union des Comores, une version par texte constitutionnel |
| `codes/<code>/` | les codes (`code-penal`, `code-des-douanes`, `code-de-la-sante-publique-...`, ...) ; chaque nouveau texte intégral remplace le précédent dans le même dossier |
| `lois/<année>/<numéro>-<objet>/` | les lois (y compris celles publiées avec leur décret de promulgation, datées du jour du décret) |
| `ordonnances/<année>/<numéro>-<objet>/` | les ordonnances |
| `decrets/<année>/<numéro>-<objet>/` | les décrets |
| `arretes/<année>/<numéro>-<objet>/` | les arrêtés |
| `deliberations/<année>/<numéro>-<objet>/` | les délibérations de l'Assemblée territoriale (période coloniale) |
| `bcc/reglements/`, `bcc/instructions/`, `bcc/circulaires/`, `bcc/decisions/` (puis `<année>/<numéro>-<objet>/`) | textes normatifs de la Banque centrale des Comores |
| `catalogue/`, `un-treaties/`, `wipo-treaties/`, `legal-system/` | faits (catalogue WIPO Lex, actes conventionnels, Wikidata) ; pas de texte de loi |

Dans chaque dossier de texte : `README.md` (intitulé, source, date et son fondement, couche texte), `visas.md`,
`art-001.md`, `art-002.md`, ... et `signatures.md` ; `texte-integral.md` quand aucun article n'est repéré.

Textes antérieurs à 1970 : git ne connaît pas ces dates ; le commit est daté du 1er janvier 1970 et le vrai jour figure
dans l'objet du commit et dans `In-force`.

`corpus.json` (`km/national/acts`) liste chaque texte : dossier, nature, numéro, date, intitulé, source.
