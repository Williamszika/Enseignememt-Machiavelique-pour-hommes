#!/usr/bin/env python3
"""Générateur des fichiers du script du jour (modèle du 17 novembre 2026).

Usage : python3 daily.py config.json   (chemins relatifs au dossier de config)
Écrit : contenus/videos/2min/<slug>.md, elevenlabs/<slug>.txt et <slug>-plan.json
(dans le dossier de config). Depuis le 9 décembre 2026 (décision de Mr Zika) :
version longue seulement ; la clé "court" est facultative et n'est plus utilisée.
la ligne du registre et le statut dans la file des thèmes.
"""
import json, os, re, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
D2 = os.path.join(REPO, 'contenus', 'videos', '2min')
NEG = "text, letters, subtitles, logo, watermark, brand names, extra fingers, deformed hands, distorted face, blurry, oversaturated, cartoon, children's faces"
VOICE = {"model": "eleven_multilingual_v2", "voice_id": "TTtB1x9U8PF0Vgf20IAP"}
LONG_DEF = [("hook", [0, 1, 2]), ("histoire", [3, 4, 5, 6]), ("situation", [7, 8, 9]), ("declic", [10, 11, 12]),
            ("transformation", [13, 14, 15, 16]), ("relance", [17]), ("miroir", [18]), ("temps_pour_toi", [19]),
            ("conseils", [20, 21, 22, 23]), ("climax", [24]), ("appel", [25]), ("cta", [26])]
SHORT_DEF = [("hook", [0, 1]), ("histoire", [2]), ("situation", [3, 4]), ("declic", [5]), ("transformation", [6, 7]),
             ("conseils", [8]), ("appel", [9]), ("cta", [10])]
REG = {"hook": "ferme", "histoire": "conteur", "situation": "ferme", "declic": "intime", "transformation": "conteur",
       "relance": "intime", "miroir": "intime", "temps_pour_toi": "intime", "conseils": "ferme", "climax": "solennel",
       "appel": "ferme", "cta": "intime"}
SPEAKER = {"miroir": "speaker in a dark room with one warm lamp, chest-up, face in soft shadow",
           "temps_pour_toi": "speaker in a dark room with one warm lamp, eyes lowered, face in soft shadow",
           "conseils": "speaker in a dark room with one warm lamp, chest-up, face in soft shadow",
           "climax": "speaker in a dark room with one warm lamp, leaning forward, face in soft shadow"}
QUOTE_TAG = "[short pause] [solemn, slow, a slight smile]"


def words(t):
    return len(re.findall(r"[\wÀ-ÿ'’-]+", t.replace('/', '').replace('— Mr Zika', '')))


def flat(line):
    return re.sub(r'\s+', ' ', line.replace(' / ', ' ').replace('/', ' ')).strip()


def last_pause(bid):
    return {"hook": 1.5, "situation": 1.8, "temps_pour_toi": 2.0}.get(bid, 1.4)


def plan(c, lines, defs, court):
    blocks = []
    for bid, idx in defs:
        segs = [{"text": flat(lines[i]), "pause_after": 0.8} for i in idx]
        segs[-1]["pause_after"] = last_pause(bid)
        if bid == "histoire":
            segs[0]["sfx"] = c["sfx"]
        shot = {"prompt": SPEAKER.get(bid) or c["shots"][bid], "motion": "push_in"}
        if bid == "histoire":
            shot["foley"] = c["foley"]
        b = {"id": bid, "register": REG[bid], "segments": segs, "shots": [shot]}
        if bid == "hook":
            b["hook_text"] = c["hook_text"]
        if bid == "relance":
            b["relance"] = True
        if bid == "cta":
            b["on_screen"] = "ABONNE-TOI · 🔔"
            b["comment_word"] = c["comment_word"]
        blocks.append(b)
    p = {"title": c["title"], "output": c["output"] + ("_court" if court else "") + ".mp4", "voice": VOICE,
         "image_provider": None, "style": c["style"], "negative": NEG, "seed": c["seed"], "character": c["character"],
         "author": "Mr Zika", "music": {"generate": False}, "room_tone": 0.02, "sons": {"source": "reel"},
         "cover": {"text": c["title"].upper(), "shot": 0}, "intro": {"title_card": False}, "blocks": blocks,
         "quote": {"text": c["quote"], "author": "Mr Zika"}}
    if court:
        p["format"] = "court (45 à 60 s)"
    return p


def v4(lines, tags, quote):
    assert len(tags) == len(lines) - 1, (len(tags), len(lines))
    out = [f"{t} {flat(l)}" for t, l in zip(tags, lines[:-1])]
    out.append(f"{QUOTE_TAG} {quote}")
    return "\n".join(out) + "\n"


def main(cfgpath):
    base = os.path.dirname(os.path.abspath(cfgpath))
    c = json.load(open(cfgpath))
    rd = lambda f: open(os.path.join(base, f)).read().strip().split('\n')
    L = rd(c["long"])
    S = rd(c["court"]) if c.get("court") else None  # décision de Mr Zika du 9 déc. 2026 : plus de version courte
    ldef, sdef = c.get("long_def", LONG_DEF), c.get("short_def", SHORT_DEF)
    nl = words("\n".join(L))
    nc = words("\n".join(S)) if S else 0
    print(nl, nc)
    assert nl <= 400 and (S is None or 110 <= nc <= 150), (nl, nc)
    slug = c["slug"]
    vl = v4(L, c["tags_long"], c["quote"])
    vc = v4(S, c["tags_court"], c["quote"]) if S else ""
    # same words check
    for txt, src in ((vl, L), (vc, S)) if S else ((vl, L),):
        a = re.sub(r'\[[^\]]*\]', '', txt).replace('«', '').replace('»', '')
        b = "\n".join(src).replace('— Mr Zika', '').replace('«', '').replace('»', '')
        assert words(a) == words(b), (words(a), words(b))
    md = open(os.path.join(base, c["md_template"])).read()
    blk = {bid: "\n".join("> " + L[i] for i in idx) for bid, idx in ldef}
    rep = dict(blk)
    rep.update({"nl": str(nl), "nc": str(nc), "quote": c["quote"], "court": "\n".join(S) if S else "", "prompteur": "\n".join(L),
                "vl": vl.strip(), "vc": vc.strip(), "character": c["character"], "neg": NEG, "hook_text": c["hook_text"]})
    for k, v in rep.items():
        md = md.replace("{{" + k + "}}", v)
    assert "{{" not in md, re.findall(r"\{\{\w+\}\}", md)
    open(os.path.join(D2, slug + ".md"), "w").write(md)
    os.makedirs(os.path.join(D2, "elevenlabs"), exist_ok=True)
    open(os.path.join(D2, "elevenlabs", slug + ".txt"), "w").write(vl)
    if S:
        open(os.path.join(D2, "elevenlabs", slug + "-court.txt"), "w").write(vc)
    for court, lines, defs in ((False, L, ldef), (True, S, sdef)) if S else ((False, L, ldef),):
        p = plan(c, lines, defs, court)
        json.dump(p, open(os.path.join(base, slug + ("-plan-court" if court else "-plan") + ".json"), "w"),
                  ensure_ascii=False, indent=1)
    reg = os.path.join(D2, "registre-m-zika.md")
    r = open(reg).read()
    if c["registre"].split('|')[1] not in r:
        open(reg, "w").write(r.rstrip('\n') + "\n" + c["registre"] + "\n")
    f = os.path.join(D2, "file-des-themes.md")
    t = open(f).read().split('\n')
    for i, line in enumerate(t):
        if line.startswith(c["file_key"]):
            t[i] = re.sub(r"\| à faire \| *\|$", f"| fait ({c['fait']}) | [script]({slug}.md) |", line)
            assert t[i] != line, "statut non trouvé"
    open(f, "w").write("\n".join(t))


if __name__ == "__main__":
    main(sys.argv[1])
