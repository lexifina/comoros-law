# Comores : l'histoire du droit dans git

<picture>
<source media="(prefers-color-scheme: dark)" srcset="data/effort-dark.svg">
<img alt="Le droit comorien dans ce dépôt : ce qu'il contient, les changements par année d'entrée en vigueur, l'exhaustivité au regard des sources officielles" src="data/effort-light.svg" width="880">
</picture>

Le droit de l'Union des Comores sous forme d'historique git : un fichier par article, un commit par version, daté du jour retenu pour son entrée en vigueur, avec le texte qui l'a faite pour auteur. Le dépôt contient le texte de 73 lois, codes, décrets et arrêtés comoriens, ainsi que les actes conventionnels des Comores, un court catalogue de ses lois et des faits sur son système juridique. `git blame` nomme le texte derrière chaque ligne ; `git log` liste chaque version.

Il fait partie de [lexifina/global-law](https://github.com/lexifina/global-law), qui le lit sous `comoros/national/acts/`. English: [README.md](README.md).

**Contenu actuel :** 225 textes, un fichier par article : 16 codes dans [`codes/`](codes/), 109 lois dans `lois/` (dont une quarantaine de lois autorisant la ratification de traités), 6 ordonnances, 30 décrets, 11 arrêtés, 2 délibérations de la période coloniale et 51 règlements, instructions et circulaires de la Banque centrale des Comores dans [`bcc/`](bcc/), de 1844 à 2026, tirés du Recueil des textes législatifs de l'Assemblée de l'Union (1979 à 2005), des recueils de la Banque centrale, des copies de FAOLEX et de WIPO Lex et du site du ministère des Finances ; [`STRUCTURE.md`](STRUCTURE.md) décrit l'arborescence. S'y ajoutent [`un-treaties/`](un-treaties/README.md), [`wipo-treaties/`](wipo-treaties/README.md), [`catalogue/`](catalogue/README.md) et [`legal-system/`](legal-system/README.md) (des faits, pas du droit).

**Provenance des textes.** Le ministère de la Justice publie les lois sur [justice.gouv.km](https://justice.gouv.km), mais ses mentions légales interdisent toute reproduction sans autorisation préalable : rien n'en est repris, et le Journal officiel n'est pas en ligne. Les textes viennent du Recueil des textes législatifs d'ordre général (1979 au 30 septembre 2005) établi par l'Assemblée de l'Union avec le PNUD, des deux recueils de la Banque centrale des Comores (celui de 2015 sur son site et une édition antérieure), des copies des textes officiels conservées par FAOLEX et WIPO Lex et des lois publiées par le ministère des Finances. Les copies prises sur des sites tiers (FAOLEX, WIPO Lex, et comores-droit.com, hors service, lu par l'Internet Archive) sont marquées `Source-status: secondary copy`. Les Comores sont membres de l'OAPI ; selon l'Accord de Bangui (annexe VII, article 6), les textes officiels d'ordre législatif ne sont pas protégés par le droit d'auteur. Pas encore repris : la Constitution de 2018 en français (seules des traductions anglaises sont en ligne ; le texte de 2001 sur WIPO Lex a une couche texte défectueuse), le Code pénal de 2020, le Code de la famille (2005) et le Code du travail (2012), dont les seules copies en ligne sont sur justice.gouv.km ou sur des sites qui refusent l'accès automatisé.

**Dates.** Chaque commit est daté à midi (Indian/Comoro) du jour du texte ou de son décret de promulgation, repris dans le trailer `In-force:` ; la date du Journal officiel n'est pas donnée par ces sources. Avant 1970, git ne connaissant pas ces dates, le commit est daté du 1er janvier 1970 et le vrai jour figure dans l'objet et dans `In-force:`.

**Licence.** Voir [`LICENSE`](LICENSE). Les apports de Lexifina (arborescence, messages de commit, outils) sont sous CC0 1.0.

Internet Archive copies of justice.gouv.km (the live site is never contacted): 2 acts carry a `Source-copy: Internet Archive` trailer; the history was rebuilt once to insert them by date.
