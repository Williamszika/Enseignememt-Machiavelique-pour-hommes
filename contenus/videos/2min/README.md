# Scripts vidéo (format court : 60 à 75 secondes depuis le 26 octobre 2026)

> **Règle de Mr Zika (29 novembre 2026) : les thèmes stoïciens et de motivation parlent de la vie en général** (travail, famille, discipline, émotions, épreuves). Les histoires de couple homme-femme vont dans « Zika le Machiavel ».

**Depuis le 18 octobre 2026**, il n'y a plus de texte du jour, de visuel, de prompt d'image ni de workflow JSON. Chaque jour, un thème de la [file](file-des-themes.md) reçoit **un seul livrable** : un script vidéo, **de 60 à 75 secondes depuis le 26 octobre 2026** (1 min 20 à 3 minutes avant), dans ce dossier : `source-NN-theme.md`. Depuis le 24 octobre, le modèle est [« Face à toi »](modele-face-a-toi.md).

## Le rôle de ce dépôt (décision de Mr Zika, 29 octobre 2026)

Ici, on fait **seulement** ceci : Mr Zika envoie un texte → on en tire les thèmes (workflow `texte-vers-scripts`) → chaque jour, un script de motivation écrit avec le skill `script-motivation-realisation` → il est poussé ici et dans le dépôt des vidéos du jour (`reseau-sociaux-bots-`). **Plus de films ni de séries ici** : tout ce qui les concerne (série « Awa », Awa la couturière, leur workflow) est dans le dépôt `Williamszika/Film-series-AI`.

## ⭐⭐ Plus de version courte : que des versions longues (décision de Mr Zika, 9 décembre 2026)

« J'aimerais que tu laisses tout ce qui est version courte, que des versions longues. » À partir du 10 décembre 2026, chaque script de motivation n'a **qu'une version longue** (3 minutes au maximum, 400 mots au plus, CTA compris), sur le modèle du 17 novembre. Plus de section « Version courte », plus de `-court.txt`, plus de `plan-court.json`. Les sections plus bas sur la version courte (23 novembre) et le format court (26 octobre) ne s'appliquent plus. Les versions courtes déjà écrites restent dans les fichiers, mais ne sont plus utilisées. « Le pardon : la suite », qui n'existait qu'en format court, a été réécrit en version longue le 9 décembre.

## ⭐ Le mercredi est réservé à « Zika le Machiavel » (règle de Mr Zika, 17 novembre 2026)

Les scripts de motivation (pensées stoïciennes et autres thèmes de cette file) continuent leur routine **du jeudi au mardi**. **Le mercredi, aucun script de motivation n'est écrit et aucune vidéo de motivation n'est publiée** : le mercredi à 10 h (heure de Berlin), seul l'épisode [Zika le Machiavel](../zika-le-machiavel/README.md) sort.

## ⭐⭐ Le modèle du 17 novembre 2026 fait foi pour TOUS les scripts qui viennent (décision de Mr Zika)

Mr Zika a relu le script de Clarisse et donné ses corrections le 17 novembre 2026. La version 2 est devenue **le modèle de tous les scripts suivants** : même tempo, même manière, même ordre. Script de référence : [source-41-tes-mots-construisent-ou-detruisent.md](source-41-tes-mots-construisent-ou-detruisent.md). **Ce modèle passe par-dessus la structure du skill et des sections plus bas** ; les règles du compte, la durée (3 min au plus), Eleven v4, la signature et le plan.json ne changent pas.

L'ordre, bloc par bloc :
1. **Accroche convaincante (0–6 s).** On ouvre sur la phrase la plus forte de l'histoire, puis on met le spectateur dedans avec une vraie question (« Et si un jour, on disait ça de toi… tu ferais quoi ? »), puis une promesse qui donne envie de rester (« Reste avec moi. Ce qu'elle a fait ensuite peut changer tes journées. »). **Jamais un simple « Et si c'était toi ? »**, trop faible.
2. **Un petit silence ou un petit bruit** avant l'histoire (1 s de silence, puis un son réel du décor : tasse posée, porte, moteur, foule).
3. **L'histoire** : un personnage, son habitude ou son problème, qui dure.
4. **Une situation qui met la personne dans l'embarras, vers la fin de l'histoire.** Il faut un événement extérieur qui la gêne : une phrase dite devant tout le monde, un geste, une scène. Un simple constat (« elle se rend compte que… ») ne suffit pas. Un silence suit.
5. **La réflexion puis le déclic** : la nuit ou le moment d'après, elle repense, se pose la question, et comprend.
6. **La décision, le lendemain** : un geste ou une phrase, puis un résultat honnête (pas de miracle).
7. **Une relance avant « Et toi ? »** : une ou deux phrases qui accrochent de nouveau (« Une seule phrase a ouvert les yeux de Clarisse. Et cette phrase… quelqu'un la pense peut-être déjà de toi. »).
8. **Le miroir et le temps pour toi** (« Et toi ? … Ferme les yeux trois secondes. Tu l'as ? Garde-le. »).
9. **Les conseils, dits à UNE personne.** **Pas de « Un, deux, trois »** ni de leçons numérotées à l'écran. Mr Zika parle à quelqu'un en face de lui : « Tu sais… », « J'aimerais que tu gardes une phrase avec toi… », « Et écoute-moi bien… ». Il donne des conseils à retenir, avec leur pourquoi et leur limite.
10. **Le climax, toujours un conseil** qui monte (« Tes mots, c'est ta réputation… Alors choisis-les. Et construis ! »).
11. **Plus de bloc « action + question oui/non ».** À la place vient un appel à changer maintenant pour ne pas en arriver là : « Change maintenant. N'attends pas qu'un jour… ». On peut aussi reposer la situation (« Et si c'était toi… »).
12. **La citation de Mr Zika**, après un silence, avec la même signature.

La question oui/non peut rester dans la légende ou dans le commentaire épinglé, mais jamais dans la voix.

Dans plan.json, les blocs sont : `hook` (avec un `sfx` d'ambiance au début du bloc suivant), `histoire`, `situation` (la gêne, `pause_after` 1 s), `declic`, `transformation`, `relance` (`"relance": true`), `miroir`, `temps_pour_toi`, `conseils`, `climax`, `appel`. Il n'y a plus de bloc `question`.

## ⭐ La voix dès la première seconde et la version courte (décision de Mr Zika, 23 novembre 2026)

**Seulement pour les prochains scripts** (consigne de Mr Zika du 23/11) : les scripts déjà écrits restent tels quels.

Décision de Mr Zika du 23 novembre 2026, après l'analyse Facebook et TikTok (la plupart des gens partent dans les 1 à 3 premières secondes, et la vidéo de 1 min 46 est la plus regardée) :

1. **La voix dès la première seconde.** Pas de titre, de logo ou d'écran noir seul au début : l'accroche est dite tout de suite, le titre s'affiche par-dessus la voix. Dans plan.json : `"intro": {"title_card": false}`.
2. **Une version courte en plus de chaque script** (45 à 60 s, 110 à 150 mots), dans le même fichier .md, section `## Version courte (45 à 60 s)` :
   - l'accroche (phrase choc + question + « Reste avec moi ») ;
   - l'histoire resserrée jusqu'à la scène gênante ;
   - le déclic et le lendemain (la phrase exacte) ;
   - un seul conseil ;
   - « Change maintenant » ;
   - un CTA court (10 à 20 mots : le mot du commentaire, abonne-toi, suis la page, la cloche) ;
   - la même citation de Mr Zika.
   Fichiers en plus : `elevenlabs/<slug>-court.txt` et un `plan-court.json` (mêmes réglages, blocs hook, histoire, situation, declic, transformation, conseils, appel, cta). Mêmes vérifications de mots entre le .md, le .txt et le plan.
   La version longue reste la référence ; la version courte sert à tester sur TikTok et Facebook.

Exemple : [bloc-08-le-pardon-la-suite.md](bloc-08-le-pardon-la-suite.md) (la suite du récit du pardon, 153 mots).

## ⭐ Les CTA de Mr Zika, personnalisés pour chaque thème (règle du 22 novembre 2026)

Juste après « Change maintenant » et **avant** le silence de la citation, Mr Zika dit un bloc **`cta`** de 25 à 40 mots, **écrit pour le thème de la vidéo** (jamais la même formule d'une vidéo à l'autre). Il contient, dans cet ordre :
1. **Le commentaire** : un mot ou une phrase tirée du thème à écrire en commentaire (« Écris "Plus de miettes" si tu as compris. »), ou une vraie question ouverte sur le thème (« Écris la phrase que tu te dis quand ça ne va pas. »). Jamais une question oui/non.
2. **Le partage, si l'histoire s'y prête** : « Envoie cette vidéo à l'ami qui… » (lié à l'histoire).
3. **L'abonnement, le suivi et la cloche**, avec une raison liée au thème ou à la rubrique : « Abonne-toi, suis la page et active la cloche des notifications : … ».

Les règles :
- **Une seule fois dans la voix, jamais au début.** Pas de « Si tu es nouveau, abonne-toi » avant l'histoire : les premières secondes sont pour l'accroche.
- **Le compte de mots inclut le CTA.**
- **À l'écran pendant le bloc** : « ABONNE-TOI · 🔔 » en bas, et le mot du commentaire en jaune.
- **La légende et le commentaire épinglé** reprennent le même mot du commentaire.
- **Dans plan.json**, ajouter un bloc `cta` après `appel`, avec `"on_screen": "ABONNE-TOI · 🔔"` et `"comment_word": "<le mot>"`.

Exemple pour le thème « Une seconde avant de répondre » : « Écris en commentaire la phrase que tu aurais voulu retenir une seconde de plus. Abonne-toi, suis la page et active la cloche : demain, une autre histoire t'attend. »

Cette règle complète le point 11 du modèle du 17 novembre : pas de question oui/non dans la voix, mais un CTA propre au thème.

## Rubrique « Zika le Machiavel » (depuis le 9 novembre 2026)

Une rubrique à part, décidée par Mr Zika : quand il envoie un texte, il dit sa rubrique ; les textes de pouvoir et de stratégie vont dans **[Zika le Machiavel](../zika-le-machiavel/README.md)** (Mr Zika parle seul à seul à un homme, voix imposante et sincère, couleur ivoirienne légère, une règle de Machiavel le vrai, son illustration, une action). Les autres thèmes restent dans cette file de motivation.

## ⭐ Depuis le 29 octobre 2026 : les scripts s'écrivent avec le skill `script-motivation-realisation`

Règle de Mr Zika : chaque script du jour est écrit en suivant le skill **`anthropic-skills:script-motivation-realisation`** (thème → histoire → leçons → motivation → action → **citation de Mr Zika**), avec sa charte (couleur or, sous-titres blanc/jaune/rouge, écran final « — Mr Zika »), ses blocs (hook, histoire en 3 ou 5 temps, miroir, leçons à 3 étages, climax, action, citation), sa note qualité sur 100 (85 au moins), et le [Registre Mr Zika](registre-m-zika.md) à lire avant et à compléter après. Le premier : [source-40-ose-le-brouillon.md](source-40-ose-le-brouillon.md).

**Signature :** toujours « — Mr Zika » (jamais « M. Zika »), en écriture manuscrite **Pinyon Script**, or #D4AF37, sous la citation (blanc, Montserrat ExtraBold) et un filet or : choix de Mr Zika du 29 octobre 2026.

Les règles de la maison restent par-dessus le skill :
- **Durée : 2 minutes au maximum** (règle de Mr Zika, 29 octobre 2026 : elle remplace les 80 s) : les durées du skill, de 40 s (environ 90 mots) à 2 min (environ 260 mots), 90 s par défaut. Jamais plus de 2 min : un thème plus riche passe en série.
- **L'histoire a un sens jusqu'au bout** : question → réponse → déclic → décision → « le lendemain » (c'est le point bas et le déclic du skill).
- **Les leçons disent pourquoi** (les 3 étages du skill : principe, preuve tirée de l'histoire, application).
- **Une seule action** à la fin (celle du skill) ; la question oui/non passe dans la légende ou le commentaire épinglé.
- **Fiction présentée comme une histoire**, jamais « histoire vraie » ; thèmes sensibles : section 11 du skill + aide réelle.
- **Les émotions en Eleven v4** (`## Version ElevenLabs (Eleven v4)` + le `.txt` dans `elevenlabs/`), et le **`plan.json`** du skill pour `video-motivation-ia`.
- **Chaque script est poussé dans le dépôt des vidéos** (`reseau-sociaux-bots-`, `videos/scripts-du-jour/AAAA-MM-JJ-<slug>/` : `script.md`, `elevenlabs.txt`, `plan.json`).

## ⚠️ Le format court fait foi (depuis le 26 octobre 2026)

Après l'analyse TikTok du 25 octobre (`analyses/tiktok-mr-drey2-2026-10-25.md`), Mr Zika a adopté ses améliorations. **Ce format court remplace la durée, la structure et l'appel à l'action décrits plus bas** ; le reste (règles du compte, tonalités, version ElevenLabs) ne change pas. Le script de référence : [source-40-perdre-sans-te-perdre.md](source-40-perdre-sans-te-perdre.md).

- **Durée : 60 à 80 secondes**, environ **150 à 200 mots** parlés (jusqu'à 85 s et 210 mots quand la phrase d'aide réelle est nécessaire ; porté à 80 s le 27 octobre pour laisser la place au « pourquoi » du conseil). Une histoire = un moment clé + la morale. Si l'histoire est trop riche : **partie 1 / partie 2** (60 à 75 s chacune ; la partie 1 s'arrête sur le moment de suspense et annonce « la suite demain »).
- **Ton visage et ta voix** : Mr Zika face caméra, filmé par lui, au moins dès l'ouverture. La voix ElevenLabs n'est qu'un dépannage.
- **Accroche en 2 secondes avec tension** : on ouvre sur **le moment de crise** de l'histoire (« Sa main est restée en l'air. La craie dedans. »), jamais sur la morale. La morale vient à la fin.
- **Le thème** n'est plus un bandeau : il devient **la couverture (miniature) de la vidéo**, et la morale est dite à la fin.
- **Une seule couche de texte** : les sous-titres animés (mot-clé en jaune), rien d'autre à l'écran.
- **Un seul appel à l'action, dit à l'oral à la fin** : une question simple, oui ou non (« Toi, on t'a déjà demandé de ne pas pleurer ? Oui ou non. »). Plus de « Répète avec moi », plus de mot à écrire, plus de « abonne-toi ».
- **Le conseil reste** (environ 20 s) : « Mon conseil : » + une règle « La prochaine fois que… » + **« Pourquoi ? Parce que… »** (ce que ça t'apporte, te permet, t'évite) + une phrase forte qui retourne la situation.
- **Structure** : accroche de crise (0:00–0:04) → l'histoire racontée à toi, avec un aparté (« Tu sais ce qui l'a sauvée ? ») (jusqu'à 0:40) → toi et la vérité, deux ou trois phrases du texte (jusqu'à 0:52) → mon conseil, avec l'aide réelle si le thème l'exige (jusqu'à 1:08) → la question oui/non (jusqu'à 1:14).
- **L'histoire a un sens jusqu'au bout** (règle de Mr Zika, 27 octobre 2026) : quand quelqu'un pose une question au personnage, on entend **sa réponse** (ou son silence, dit clairement), puis **le déclic** (un fait concret qui le fait réfléchir : il fait un compte, il voit quelque chose, il entend sa propre phrase) et **la décision** qu'il prend, avant de passer à « Tu sais ce qu'il a fait le lendemain ? ». Aucune scène ne reste en suspens : la personne qui écoute doit comprendre chaque étape sans deviner.
- **Le conseil dit pourquoi** (règle de Mr Zika, 27 octobre 2026) : après « Mon conseil : la prochaine fois que… », une phrase « Pourquoi ? Parce que… » qui montre où ça mène, concrètement : ce que ça va **t'apporter** (des clients qui reviennent, de l'argent que tu peux compter, du sommeil, de la fierté), ce que ça va **te permettre** de faire, et ce que ça va **t'éviter** (tout recommencer à zéro, craquer devant tout le monde). Du concret et du possible, jamais une promesse magique.
- **Jamais « histoire vraie »** ni « je l'ai vue chez nous » : nos histoires sont inventées et restent présentées comme des histoires (« Appelons-la… »).
- **Légende** : une ou deux lignes + la même question oui/non. **Hashtags (3 à 5)** : #mrzika + #diasporaafricaine + #motivation + un hashtag du thème (+ un pays si l'histoire s'y passe). Plus de #machiavel sur les histoires de famille.
- **Publication** : le soir, **19 h–21 h UTC** (test de deux semaines). Partager en story WhatsApp et Facebook, demander à 5 proches de commenter dans les 30 premières minutes, répondre à chaque commentaire dans la première heure.

## Le modèle « Face à toi » (depuis le 24 octobre 2026, à la demande de Mr Zika)

**Mr Zika parle seul à seul à la personne qui écoute, comme en appel vidéo, et au milieu il lui raconte une histoire comme à quelqu'un assis en face de lui.** Le modèle et son exemple : [modele-face-a-toi.md](modele-face-a-toi.md). Les scripts écrits du 18 au 22 octobre (histoire lue comme un récit, puis « Et toi ? ») restent dans ce dossier, mais ne servent plus de modèle.

- **« C'est à toi que je parle » dès la 3e seconde**, puis sa scène à elle en deux ou trois phrases concrètes (la mâchoire serrée, le petit rire, le pouce au-dessus du bouton), et « Je vais te raconter une histoire. »
- **L'histoire, racontée à la personne** : une personne (« Appelons-la Ramatou », « Un homme, à Douala »), un problème, un moment qui serre le cœur, une phrase dite par quelqu'un, un tournant, une fin honnête. Mr Zika s'interrompt et la fait entrer dedans : « Tu sais ce qu'elle répond ? », « Attends, la suite. », « Tu imagines ? », « Tu vois la scène ? ». **Toujours présentée comme une histoire** : jamais « je l'ai vu », jamais un client ni un fait réel.
- **Ce que la personne se dit en écoutant**, cité, puis démonté en une phrase.
- **Savoir parler à l'autre** : des mots de tous les jours, des phrases courtes, pas de leçon. On parle à une personne, pas à une foule. On raconte, on demande, on laisse un silence, on aide.
- **Un seul geste, fait pendant la vidéo**, souvent le geste du personnage (« Fais comme elle. Là. Pendant que je parle. »), avec de vrais silences.
- **La fin : un conseil très motivant** (demande de Mr Zika, 24 octobre) : « Et maintenant, écoute mon conseil. » Une règle de vie claire, une phrase forte, la voix qui monte ; puis la phrase à répéter, le mot à écrire en commentaire, et une dernière phrase à l'impératif.
- **Femme ou homme : chaque phrase dite à « tu » marche pour les deux.** Pas d'adjectif accordé avec « tu » (« la colère monte », pas « tu es furieux ») ; pas de « frère » tout seul. On alterne héroïne et héros d'un jour à l'autre.
- **Les mots du texte, avec mesure** : deux à quatre phrases du texte envoyé, dans leur version juste, indiquées en tête du fichier avec leur numéro. Pas plus : le reste, ce sont les mots simples de Mr Zika.
- **Durée** : entre 1 min 20 et 3 minutes, environ **300 à 400 mots** parlés, silences compris (jamais plus de 180 s).

## La structure

| Temps (environ) | Partie | Ce qu'on fait |
|---|---|---|
| 0:00–0:03 | **Le thème à l'écran** | Quelques mots seuls, sur fond sobre. Aucun son |
| 0:03–0:18 | **Je te vois** | « Attends. C'est à toi que je parle. » Sa scène en deux ou trois phrases, puis « Je vais te raconter une histoire. » |
| 0:18–1:20 | **L'histoire, racontée à toi** | Une personne, chronologique, simple, avec des questions et des apartés à la personne qui écoute |
| 1:20–1:35 | **Ce que tu te dis** | « Et toi, en m'écoutant, tu te dis peut-être : … », puis démonté en une phrase |
| 1:35–1:55 | **Si j'étais assis en face de toi** | La vérité du thème, avec deux à quatre phrases du texte, dites doucement |
| 1:55–2:20 | **Fais-le avec moi, maintenant** | Un seul geste, en direct, silences gardés au montage. Violence, deuil, humiliation, contrôle, idées noires : la phrase d'aide réelle ici |
| 2:20–2:55 | **Mon conseil pour toi** | **Un conseil très motivant**, pour la vie et pas seulement pour ce soir : la voix monte, on se redresse. « Et maintenant, écoute mon conseil. » Une règle claire (« La prochaine fois que… »), une phrase forte qui retourne la situation, une image d'énergie ou de force. Puis « Répète avec moi : … », « Écris-le ici : … », et une dernière phrase à l'impératif, dite droit dans l'objectif |

L'**agent expert en motivation** (`.claude/agents/expert-motivation.md`) écrit les scripts dans cette forme. Il « sculpte » d'abord, phrase par phrase, chaque texte que Mr Zika envoie, et il en tire les thèmes et les histoires.

## Le conseil final, dans tous les scripts (adopté par Mr Zika le 24 octobre 2026)

Chaque script finit par **« Mon conseil pour toi »**, environ 30 secondes, le seul moment où l'énergie monte vraiment (on se redresse, la voix se pose et devient ferme, une note grave revient). Toujours en cinq temps :
1. **L'annonce** : « Et maintenant, écoute mon conseil. Garde-le toute ta vie. »
2. **Une règle de vie claire** : « La prochaine fois que… » (on te provoque, une phrase te dit « ce n'est pas pour toi »…), avec un acte simple (« Prends deux minutes. Puis dis ta limite, la tête haute. »).
3. **Une phrase forte qui retourne la situation** : « La personne qui te met en colère ne doit jamais devenir celle qui te dirige. », « Cette phrase s'arrête avec toi. »
4. **Une image d'énergie ou de force** : « Ta colère, c'est de l'énergie. Mets-la dans ce que tu construis. », « Chaque chose que tu apprends, c'est une porte que tu ouvres pour toute ta famille. »
5. **La fin** : « Répète avec moi : … », « Écris-le ici : … », puis une dernière phrase à l'impératif, droit dans l'objectif.

Jamais de promesse magique dans le conseil. Pour tenir sous 3 minutes, on raccourcit l'histoire ou les autres parties, jamais le conseil. Le conseil revient aussi en une ligne dans la légende (« Mon conseil : … »).

## Les tonalités et la version ElevenLabs (depuis le 25 octobre 2026)

Chaque script porte deux choses en plus, pour que la voix touche plus de monde : **la tonalité de chaque partie** (comment Mr Zika prononce les mots) et une **version ElevenLabs** à coller telle quelle dans ElevenLabs (modèle **Eleven v3**), avec des balises d'émotion entre crochets.

### La tonalité, partie par partie

| Partie | Tonalité (pour Mr Zika et pour ElevenLabs) | Balises ElevenLabs |
|---|---|---|
| Je te vois | Basse, proche, lente, comme au téléphone tard le soir. On arrête la personne sans crier | `[softly]` `[gently]` |
| L'histoire | Voix de conteur, chaude. Elle descend sur le moment dur, remonte un peu sur la phrase dite par quelqu'un | `[warmly]` `[sad]` `[whispers]` |
| Les apartés (« Tu sais ce qu'il fait ? ») | Une petite montée, presque un sourire, puis on attend | `[curious]` puis `[pause]` |
| Ce que tu te dis | Lente, compréhensive, sans moquerie : on cite la pensée comme si c'était la sienne | `[gently]` `[slowly]` |
| Si j'étais assis en face de toi | Grave et lente, chaque phrase posée ; le mot en gras un peu plus appuyé | `[serious]` `[softly]` |
| Fais-le avec moi | Très calme, presque murmurée ; les silences comptent | `[calm]` `[whispers]` `[exhales]` |
| La phrase d'aide | Grave, lente, très claire, sans effet. On ne joue pas : on informe | `[serious]` `[slowly]` |
| Mon conseil pour toi | On monte d'un cran : ferme, rythmée, presque martelée. Une petite pause avant chaque mot fort. La toute dernière phrase redescend, plus lente et chaude | `[determined]` `[firmly]` puis `[warmly]` |

### Les règles de la version ElevenLabs
- **Texte seul**, sans gras, sans minutage, sans indications entre parenthèses : ElevenLabs lirait tout à voix haute.
- **Les balises en anglais**, entre crochets, juste avant la phrase qu'elles colorent. Une ou deux balises par phrase, pas plus.
- **Les pauses** : `…` pour une respiration, `[pause]` pour environ une seconde, `[long pause]` pour les silences longs. Les silences de 4 secondes s'allongent ensuite au montage, si la voix ne les tient pas.
- **Le thème à l'écran n'est pas lu** : il est écrit à l'image.
- **Réglages** : Eleven v3, stabilité « Creative » ou « Natural » (« Robust » suit moins les balises). Générer deux ou trois prises par partie et garder la plus juste.

### Eleven v4 pour tous les nouveaux scripts (règle de Mr Zika, 25 octobre 2026)
- La version ElevenLabs s'écrit pour **Eleven v4** (sorti fin septembre 2026), section `## Version ElevenLabs (Eleven v4)`.
- **Balises combinées et décrites en mots**, en anglais : `[warm storyteller voice]`, `[tired, sighing]`, `[curious, with a small smile]`, `[determined, voice rising]`, `[serious, slow, every word weighed]`. Une balise par phrase, deux ou trois mots dedans. Pauses : `[short pause]`, `[pause]`, `…`.
- **Une seule génération** si le texte fait moins de 3 000 caractères (c'est le cas au format court) ; sinon couper aux paragraphes.
- Stabilité basse pour plus d'émotion ; deux ou trois prises, garder la meilleure. Si une balise est lue comme un son, la remplacer par une description de la voix.
- Le script de référence : [source-40-quelle-part-depend-de-toi.md](source-40-quelle-part-depend-de-toi.md).
- **La voix** : la voix clonée de Mr Zika seulement (jamais celle de quelqu'un d'autre). Si la voix est générée, le signaler sur TikTok (« Contenu généré par IA »).

## Ce que contient chaque fichier
1. En tête : la durée, **les phrases tirées des textes envoyés** (deux à quatre, numéros et lien vers la sculpture), ce qui est laissé de côté, la phrase à répéter et le mot à écrire.
2. **Le script minuté**, avec les indications entre parenthèses (*très près*, *plus bas*, *silence 4 s*) et les mots à appuyer en **gras**.
3. **Le texte à l'écran**, minuté, avec peu de texte, pour garder le face-à-face.
4. **Le tournage** en quelques lignes.
5. **La légende**, avec 3 à 5 hashtags dont #MrZika, qui rappelle la phrase et le mot à écrire.
6. **La version ElevenLabs** : le texte seul, avec les balises d'émotion en anglais entre crochets, prêt à coller dans Eleven v4 (depuis le 25 octobre 2026).
7. **Le fichier `elevenlabs/source-NN-<slug>.txt`** : la même version ElevenLabs, seule, dans [elevenlabs/](elevenlabs/README.md). C'est ce fichier que le dépôt des vidéos (`reseau-sociaux-bots-`) récupère pour fabriquer la voix et la vidéo.

**Règle de Mr Zika (25 octobre 2026) : tous les scripts, maintenant et à l'avenir, sont livrés avec les émotions à l'intérieur** (la tonalité dans le script, la version ElevenLabs à la fin, et le fichier `.txt`).

## Le tournage
- **Un seul cadre** : le téléphone à hauteur des yeux, à 50 cm, comme un appel vidéo. Assis, lumière douce de face, le regard dans l'objectif. L'histoire se raconte comme à un ami : on se penche, on sourit, on baisse la voix.
- **Une seule prise si possible**, sans plans de coupe : l'impression d'être là, en vrai.
- **Les silences restent** au montage (le « Souffle » de 4 secondes ne se coupe pas).
- **Musique** : aucune, ou une seule note grave très basse.
- **Sous-titres** gros, centrés ; le mot-clé en or.

## Les règles du compte (elles ne changent pas)
Histoires présentées comme des histoires, jamais comme un fait vu ou un client. Jamais de citation inventée. Pas de « toutes les femmes », pas de technique, pas de mot qui déclenche la modération (soumission, dominée, dresser). On ne promet rien sur personne : on parle de ce que la personne fait. Secouer l'excuse, jamais humilier la personne. Si le thème touche à la violence, au contrôle ou aux idées noires, on oriente d'abord vers une aide réelle.

## Un thème par jour : la file

Chaque jour, la routine prend **le premier thème « à faire »** de [file-des-themes.md](file-des-themes.md), le fait écrire en script par l'agent expert en motivation (relu et corrigé), le marque « fait » avec son lien, et l'envoie à Mr Zika. Quand la file est vide, elle demande un nouveau texte.

## Quand Mr Zika envoie un texte : le workflow

1. Le texte est enregistré tel quel dans `sources/NN-texte-integral.md`, **phrase par phrase, numérotées** (A-001, A-002…).
2. On lance le workflow **`texte-vers-scripts`** (`.claude/workflows/texte-vers-scripts.js`) avec `{numero: "NN", source: "sources/NN-texte-integral.md"}`. L'agent expert en motivation :
   - **lit tout le texte** : de quoi il parle, tous ses thèmes, ce que chacun veut dire, les phrases exactes qui les portent, ce qu'il faut corriger ;
   - **le sculpte phrase par phrase** : `analyses/NN-sculpture-*.md` ;
   - **ajoute ses thèmes à la fin de la file**, du plus fort au moins fort : un script par jour ensuite ;
   - rassemble tout dans **`analyses/NN-themes-et-scripts.md`**, la fiche à lire en premier.
   - Avec `max_scripts: N`, il écrit aussi N scripts tout de suite, chacun relu par un relecteur exigeant puis corrigé.
