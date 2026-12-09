# Générateur du script du jour

`daily.py` écrit, à partir d'une config JSON, les fichiers d'un script de motivation au modèle du 17 novembre 2026 :
le `.md` dans `contenus/videos/2min/`, les deux `.txt` Eleven v4, `plan.json` et `plan-court.json`, la ligne du registre et le statut « fait » dans la file des thèmes.

```
python3 outils/scripts-du-jour/daily.py <dossier>/sNN.json
```

Config : `long` et `court` (textes, une ligne par phrase, la dernière est la citation « … » — Mr Zika), `md_template` (avec les champs `{{hook}}`, `{{histoire}}`, … `{{vl}}`, `{{vc}}`), `slug`, `title`, `output`, `seed`, `quote`, `hook_text`, `comment_word`, `character`, `style`, `sfx`, `foley`, `shots` (un prompt par bloc), `tags_long` et `tags_court` (autant que de lignes moins une), `registre`, `file_key`, `fait`. `long_def` et `short_def` sont facultatifs (découpage des blocs par défaut : 28 lignes en longue, 12 en courte).

**Décision de Mr Zika du 9 décembre 2026 : plus de version courte.** On n'écrit que la version longue. Les clés `court` et `tags_court` sont facultatives : sans elles, l'outil n'écrit ni `-court.txt` ni `plan-court.json`, et le modèle `.md` n'a plus de section « Version courte » ni de champs `{{court}}`, `{{nc}}`, `{{vc}}`.
