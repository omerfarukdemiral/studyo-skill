#!/usr/bin/env python3
"""Stüdyo: görsel ve video prompt yönetmeni (komut satırı aracı).

Prompt kurallarını (beş katman, dört alışkanlık, kamera dili, model profilleri,
tutarlılık, düzenleme, video, çekim listesi, iki karakter) kod olarak uygular.
Bağımlılığı yok; Python 3.9+.

Kullanım:
  python studyo.py new     urun > proje.json        (tarifler: new --list)
  python studyo.py formats
  python studyo.py card    proje.json --char defne
  python studyo.py image   proje.json --model gpt-image [--camera-first]
  python studyo.py video   proje.json --shot 2 --model veo
  python studyo.py film    proje.json --image-model nano-banana --video-model kling [--out film.md]
  python studyo.py edit    "Change her raincoat to emerald green" [--keep "Defne, the desk"]
  python studyo.py lint    "<prompt>" [--kind image|video|edit] [--chars Defne,Kerem]
  python studyo.py vocab   [scale|angle|lens|composition|move|light|style]
  python studyo.py models
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Sözlük: Türkçe terim -> İngilizce prompt ifadesi (02-kamera-dili, 01-gorsel-anatomi)
# ---------------------------------------------------------------------------
VOCAB: dict[str, dict[str, str]] = {
    "scale": {
        "çok geniş plan": "extreme wide shot",
        "geniş plan": "wide shot",
        "boy plan": "full shot",
        "orta plan": "medium shot",
        "orta yakın plan": "medium close-up",
        "ikili orta plan": "medium two-shot",
        "yakın plan": "close-up",
        "detay plan": "extreme close-up",
    },
    "angle": {
        "kuş bakışı": "bird's-eye view, top-down",
        "üst açı": "high-angle shot",
        "göz hizası": "eye-level shot",
        "alt açı": "low-angle shot",
        "solucan bakışı": "worm's-eye view",
        "yatık açı": "dutch angle, tilted horizon",
        "omuz üstü": "over-the-shoulder shot",
        "karşı çekim": "reverse over-the-shoulder shot",
        "öznel çekim": "POV shot, first-person view",
        "tepeden": "top-down flat lay",
        "45 derece": "45-degree angle",
        "üç çeyrek": "three-quarter view",
    },
    "lens": {
        "ultra geniş": "16mm ultra wide-angle lens",
        "geniş açı": "24mm wide-angle lens",
        "normal": "50mm standard lens",
        "35mm": "35mm lens",
        "makro": "100mm macro lens",
        "portre": "85mm portrait lens",
        "telefoto": "200mm telephoto lens, background compression",
    },
    "composition": {
        "üçler kuralı": "rule of thirds composition",
        "simetri": "perfectly symmetrical centered composition",
        "yönlendiren çizgiler": "leading lines composition",
        "çerçeve içinde çerçeve": "frame within a frame",
    },
    "move": {
        "sabit": "locked-off static camera, no camera movement",
        "pan": "slow pan from left to right, staying in one place",
        "tilt": "slow tilt up",
        "dolly in": "slow dolly in: the camera physically moves toward the subject",
        "dolly out": "slow dolly out: the camera physically moves away from the subject",
        "zoom": "slow zoom in",
        "takip": "tracking shot following the subject",
        "geri takip": "tracking shot: the camera moves backward at the subject's pace",
        "vinç": "crane shot rising up, revealing the surroundings",
        "vinç iniş": "slow crane down from rooftop height to street level",
        "yörünge": "the camera orbits around the subject in a smooth 90-degree arc, keeping the subject centered",
        "el kamerası": "handheld camera, natural documentary shake",
        "yavaş yaklaşma": "slow push-in",
    },
    "light": {
        "altın saat": "golden hour sunlight, warm rim light",
        "mavi saat": "blue hour, cool ambient light",
        "yağmurlu akşam": "rainy blue-hour evening, cool blue ambient light mixed with warm lamp glow and neon reflections on wet surfaces",
        "bulutlu sabah": "soft overcast morning light, diffused and even",
        "kış sabahı": "soft winter morning light",
        "sert öğle": "harsh midday sun, hard shadows",
        "mum ışığı": "warm candlelight",
        "rembrandt": "Rembrandt lighting",
        "kontur": "rim light",
        "arkadan": "backlight",
        "neonlu gece": "rainy night with neon reflections",
        "stüdyo yumuşak": "soft diffused studio lighting from the upper left, subtle soft shadow beneath",
        "stüdyo dramatik": "single hard key light from the side, deep shadows, dark background",
        "pencere ışığı": "soft natural window light from the side",
        "gün ışığı": "bright natural daylight",
    },
    "style": {
        "film fotoğraf": "shot on Kodak Portra 400 film, natural grain",
        "suluboya": "loose watercolor illustration, visible paper texture, soft color bleeds",
        "3d": "stylized 3D animated film still, soft subsurface skin",
        "çizgi roman": "graphic novel panel, bold ink lines, flat halftone colors",
        "sinematik": "cinematic, realistic motion",
        "belgesel": "natural, documentary style",
        "sakin": "calm, intimate, cinematic",
        "enerjik": "energetic, lively, cinematic",
        "ürün fotoğrafı": "clean commercial product photography",
        "editoryal": "editorial photography, natural colors",
        "telefon videosu": "handheld smartphone footage, natural colors, casual authentic feel",
        "eskiz": "rough pencil storyboard sketch, grayscale, simple shapes",
        "guaj": "soft gouache illustration, visible brush texture, warm muted palette",
        "düz vektör": "flat vector-style illustration, two solid flat colors, thick rounded strokes",
    },
}

FORMATS: dict[str, tuple[str, str]] = {
    "instagram-dikey": ("4:5", "Instagram gönderi, akışta en geniş alan"),
    "instagram-kare": ("1:1", "Kare gönderi, ürün kataloğu"),
    "hikaye": ("9:16", "Hikâye, Reels, TikTok, Shorts"),
    "reels": ("9:16", "Hikâye, Reels, TikTok, Shorts"),
    "youtube": ("16:9", "YouTube kapak ve video, sunum, web hero"),
    "linkedin": ("1.91:1", "LinkedIn / X bağlantı görseli"),
    "afis": ("2:3", "Afiş, baskı"),
    "sinematik": ("2.39:1", "Sinematik geniş kadraj"),
}


def aspect_of(v: str | None) -> str:
    if not v:
        return ""
    return FORMATS.get(tr_lower(v).replace("â", "a").replace("ş", "s").replace("ı", "i"), (v, ""))[0]


IMAGE_MODELS = ["nano-banana", "gpt-image", "midjourney", "seedream", "flux", "generic"]
VIDEO_MODELS = ["veo", "kling", "seedance", "generic"]

MOVE_WORDS = [
    r"\bpan(?:s|ning)?\b", r"\btilt(?:s|ing)? (?:up|down)\b", r"\bdolly\b", r"\bzoom(?:s|ing)?\b",
    r"\btracking\b", r"\bcrane\b", r"\borbit(?:s|ing)?\b", r"\bhandheld\b", r"\bpush-in\b", r"\bpull-out\b",
]


def tr_lower(s: str) -> str:
    return s.replace("İ", "i").replace("I", "ı").lower().strip()


def term(kind: str, value: str | None) -> str:
    """Türkçe terimi sözlükten çevir; sözlükte yoksa değeri olduğu gibi döndür."""
    if not value:
        return ""
    return VOCAB.get(kind, {}).get(tr_lower(value), value.strip())


def sentence(s: str) -> str:
    s = s.strip().rstrip(",;")
    if not s:
        return ""
    s = s[0].upper() + s[1:]
    return s if s[-1] in ".!?\"" else s + "."


def join_nonempty(parts, sep=", "):
    return sep.join(p.strip() for p in parts if p and p.strip())


# ---------------------------------------------------------------------------
# Karakter kartı (04-tutarlilik)
# ---------------------------------------------------------------------------
def identity_card(c: dict) -> str:
    """Defne, a 28-year-old ... with <hair>, <face>, <accessories>, wearing <outfit>
    Ürün ya da hazır kart için: {"card": "..."} doğrudan kullanılır."""
    if c.get("card"):
        return c["card"]
    features = join_nonempty([c.get("hair"), c.get("face"), c.get("accessories")])
    out = c["name"]
    if c.get("descriptor"):
        out += f", a {c['descriptor']}"
    if features:
        out += (", with " if " who " in f" {c.get('descriptor', '')} " else " with ") + features
    if c.get("outfit"):
        out += f", wearing {c['outfit']}"
    return out


def short_card(c: dict) -> str:
    if c.get("card") and not c.get("short"):
        return c["card"]
    return c["name"] + (f" ({c['short']})" if c.get("short") else "")


def sheet_prompt(c: dict) -> str:
    if c.get("kind") == "product":
        return (f"Product reference sheet of {identity_card(c)}: front view, side view, back view and top view, "
                "plain light gray background, even soft studio lighting, sharp focus.")
    return (f"Character reference sheet of {identity_card(c)}. Front view, side view, back view and a "
            "close-up portrait, full body, neutral standing pose, plain light gray background, even studio lighting.")


# ---------------------------------------------------------------------------
# Görsel prompt (01, 02, 03)
# ---------------------------------------------------------------------------
def camera_sentence(cam: dict) -> str:
    return join_nonempty([
        term("scale", cam.get("scale")),
        term("angle", cam.get("angle")),
        term("lens", cam.get("lens")),
        term("composition", cam.get("composition")),
        cam.get("dof", ""),
        cam.get("extra", ""),
    ])


def text_sentence(t: dict | None) -> str:
    if not t or not t.get("content"):
        return ""
    where = t.get("on", "a poster on the wall")
    typo = t.get("typography", "bold hand-lettered type")
    return f'{where[0].upper() + where[1:]} clearly reads "{t["content"]}" in {typo}.'


def reference_preamble(chars: list[dict], model: str) -> str:
    if not chars:
        return ""
    if model == "seedance":
        return " ".join(f"{c['name']} is @Image{c.get('_ref', i + 1)}." for i, c in enumerate(chars))
    if len(chars) == 1:
        c = chars[0]
        if c.get("kind") == "self":
            return ("Use the attached photo as the identity reference; keep the person's face and identity "
                    "exactly as in the reference photo.")
        if c.get("kind") == "product":
            return (f"Use the attached product photo as the reference for {c['name']}; keep its shape, color, "
                    "logo and proportions exactly as in the reference.")
        return (f"Use the attached character sheet as the reference for {c['name']}; keep "
                f"{c.get('pronoun', 'their')} face, hair, accessories and outfit identical to the reference.")
    ordinals = ["first", "second", "third", "fourth"]
    lines = [f"{c['name'].upper()} ({ordinals[i]} reference image): {c.get('short') or identity_card(c)}."
             for i, c in enumerate(chars)]
    return " ".join(lines) + " Keep each person's face, hair and outfit identical to their own reference; do not mix their features."


def positions_sentence(positions: dict, chars: dict) -> str:
    if not positions or len(positions) < 2:
        return ""
    parts = [f"{chars[k]['name'] if k in chars else k} is always on the {v.upper()}" for k, v in positions.items()]
    return ", ".join(parts) + "."


def build_image(spec: dict, model: str = "generic", camera_first: bool = False) -> str:
    chars = spec.get("characters", {})
    g = spec.get("global", {})
    img = spec["image"]
    who = img.get("characters", [])
    refs = img.get("references", False)

    multi_ref = refs and len(who) > 1
    subj_bits = [(short_card(chars[k]) if multi_ref else identity_card(chars[k])) for k in who if k in chars]
    subject = join_nonempty([" and ".join(subj_bits) if subj_bits else img.get("subject", ""), img.get("action", "")])
    environment = img.get("environment") or g.get("environment", "")
    light = term("light", img.get("light") or g.get("light"))
    camera = camera_sentence(img.get("camera", {}))
    style = term("style", img.get("style") or g.get("style"))
    img = dict(img, aspect=img.get("aspect") or g.get("aspect", ""))

    body = [sentence(subject), sentence(environment), positions_sentence(img.get("positions", {}), chars),
            sentence(light), sentence(camera), sentence(style), text_sentence(img.get("text"))]
    if camera_first and camera:
        body.insert(0, body.pop(4))
    prompt = " ".join(p for p in body if p)

    if refs and who and model in ("nano-banana", "gpt-image", "seedream", "seedance", "generic"):
        prompt = reference_preamble([chars[k] for k in who if k in chars], model) + " " + prompt
    return adapt_image(prompt, model, img)


def adapt_image(prompt: str, model: str, img: dict) -> str:
    aspect = aspect_of(img.get("aspect"))
    if model == "midjourney":
        prompt = prompt.replace('"', "'") if not img.get("text") else prompt
        params = []
        if aspect:
            params.append(f"--ar {aspect}")
        if img.get("sref"):
            params.append(f"--sref {img['sref']}")
        if img.get("avoid"):
            params.append("--no " + ", ".join(img["avoid"]))
        return prompt + (" " + " ".join(params) if params else "")
    if aspect and model != "midjourney":
        prompt += f" Aspect ratio {aspect}."
    return prompt


# ---------------------------------------------------------------------------
# Video prompt (06, 07)
# ---------------------------------------------------------------------------
def build_video(spec: dict, shot: dict, model: str = "generic") -> dict:
    chars = spec.get("characters", {})
    g = spec.get("global", {})
    positions = shot.get("positions", {})
    actions = shot.get("actions", {})

    cam = join_nonempty([term("scale", shot.get("scale")), term("angle", shot.get("angle"))])
    move = term("move", shot.get("move"))
    camera = sentence(join_nonempty([cam, move, shot.get("camera_note", "")]))

    action_bits = []
    for key, act in actions.items():
        c = chars.get(key, {"name": key})
        name = c["name"]
        if len(actions) > 1 or len(positions) > 1:
            pos = positions.get(key)
            tag = f", on the {pos}" if pos else ""
            look = f" in the {c['signature']}" if c.get("signature") else ""
            action_bits.append(sentence(f"{name}{tag}{look}, {act}"))
        else:
            action_bits.append(sentence(f"{name} {act}"))

    micro = sentence(join_nonempty(shot.get("micro", [])))
    physics = sentence(shot.get("physics", "") or g.get("physics", ""))
    tempo = sentence(term("style", shot.get("tempo") or g.get("tempo")))

    parts = [camera, " ".join(action_bits), micro, physics, tempo]
    prompt = " ".join(p for p in parts if p)

    negative = ""
    if model == "veo":
        audio = shot.get("audio") or g.get("audio")
        dlg = shot.get("dialogue", [])
        if audio:
            prompt += " " + sentence("Audio: " + audio)
        for d in dlg:
            who = chars.get(d["who"], {"name": d["who"]})["name"]
            how = f" {d['how']}" if d.get("how") else ""
            prompt += f' {who} says{how}: "{d["line"]}"'
    elif model == "kling":
        negative = ", ".join(shot.get("avoid") or g.get("avoid") or
                             ["blurry", "distorted hands", "extra fingers", "morphing face", "flickering"])
    elif model == "seedance":
        order = list(chars)
        keys = shot.get("in_frame") or list(actions)
        involved = [dict(chars[k], _ref=order.index(k) + 1) for k in keys if k in chars]
        if involved:
            prompt = reference_preamble(involved, "seedance") + " " + prompt
    return {"prompt": prompt, "negative": negative}


def build_start_frame(spec: dict, shot: dict, model: str = "generic") -> str:
    g = spec.get("global", {})
    who = shot.get("in_frame") or list(shot.get("actions", {}).keys())
    img = {
        "characters": who,
        "references": True,
        "action": shot.get("frame", ""),
        "environment": shot.get("environment") or g.get("environment", ""),
        "light": shot.get("light") or g.get("light"),
        "positions": shot.get("positions", {}),
        "camera": {"scale": shot.get("scale"), "angle": shot.get("angle"), "lens": shot.get("lens"),
                   "composition": shot.get("composition"), "extra": shot.get("camera_note", "")},
        "style": shot.get("frame_style") or g.get("frame_style") or g.get("style"),
        "aspect": g.get("aspect", "16:9"),
    }
    return build_image({"characters": spec.get("characters", {}), "global": {}, "image": img}, model)


# ---------------------------------------------------------------------------
# Düzenleme (05)
# ---------------------------------------------------------------------------
def build_edit(change: str, keep: str | None = None) -> str:
    change = sentence(change)
    keep_line = f"Keep {keep} exactly the same, and keep everything else exactly the same." if keep \
        else "Keep everything else exactly the same."
    return f"{change} {keep_line}"


# ---------------------------------------------------------------------------
# Lint (01, 06, 07, 09)
# ---------------------------------------------------------------------------
VAGUE = ["beautiful", "stunning", "aesthetic", "gorgeous", "amazing", "breathtaking", "awesome", "epic",
         "güzel", "estetik", "muhteşem", "harika", "etkileyici", "şık"]
LEGACY = ["8k", "4k", "16k", "masterpiece", "best quality", "ultra realistic", "ultra-realistic", "hyperrealistic",
          "highly detailed", "ultra gerçekçi", "hiper gerçekçi", "trending on artstation", "award winning", "award-winning", "unreal engine"]
NEG_OK = ["no camera movement", "no music", "no dialogue"]


def lint(text: str, kind: str = "image", chars: list[str] | None = None) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    low = text.lower()
    words = re.findall(r"\S+", text)

    for w in VAGUE:
        if re.search(rf"(?<!\w){re.escape(w)}(?!\w)", low):
            out.append(("UYARI", f'"{w}" ölçülemez; somut tarif yaz (ör. ışığın saati, yönü, rengi).'))
    for w in LEGACY:
        if w in low:
            out.append(("UYARI", f'"{w}" eski bir etiket; bugünkü modellerde neredeyse etkisiz, sil.'))

    stripped = low
    for ok in NEG_OK:
        stripped = stripped.replace(ok, "")
    if re.search(r"\b(no|without|don't|do not|never)\b", stripped) or "olmasın" in stripped:
        out.append(("UYARI", "Olumsuz ifade var. Yasaklamak yerine istediğini tarif et "
                              "(ör. 'no people' → 'deserted street at dawn'). Negatif alan varsa oraya taşı."))

    if re.search(r"\b(in the style of|style of|by [A-Z][a-z]+ [A-Z][a-z]+)", text):
        out.append(("UYARI", "Sanatçı adıyla stil istenmiş olabilir. Tekniği tarif et: malzeme + teknik + doku."))

    if re.search(r"\b(reads|says|written|signage|sign that|caption|label that|headline|lettering|the words)\b", low) and '"' not in text:
        if kind == "image":
            out.append(("UYARI", 'Görselde metin isteniyor gibi ama tırnak yok. Metni "tırnak içinde" ve yazı tipiyle yaz.'))
    quoted = re.findall(r'"([^"]+)"', text)
    if kind == "video" and any(ch in q for q in quoted for ch in "çğıöşüÇĞİÖŞÜ"):
        out.append(("BİLGİ", "Diyalog Türkçe. Telaffuzu ve dudak senkronunu dinleyerek kontrol et; sorun olursa cümleyi kısalt."))
    elif any(ch in q for q in quoted for ch in "İıŞşĞğ"):
        out.append(("BİLGİ", "Tırnak içinde Türkçe karakter var. Üretimden sonra harf harf kontrol et "
                              "(büyük harfe çeviren modeller 'İ'yi 'I' yapabiliyor). Metin kritikse GPT Image."))

    outside = re.sub(r'"[^"]*"', "", text)
    if any(re.search(r"[çğıöşü]", w) and not w[0].isupper() for w in re.findall(r"[^\W\d_]+", outside)):
        out.append(("BİLGİ", "Prompt'ta tırnak dışında Türkçe var. Çoğu model İngilizce prompt'ta daha tutarlı."))

    if len(words) > 120:
        out.append(("UYARI", f"{len(words)} kelime. 120'yi aşınca sona kalan bilgi zayıflar; kısalt ya da önemli olanı başa al."))
    if kind == "image" and len(words) < 12:
        out.append(("UYARI", "Çok kısa. Yazmadığın her kararı model verir: beş katmanı (özne, ortam, ışık, kamera, stil) doldur."))

    names = chars or []
    if kind == "image" and names:
        first = min((low.find(n.lower()) for n in names if n.lower() in low), default=-1)
        if first > len(low) * 0.5:
            out.append(("UYARI", "Özne prompt'un ikinci yarısında. Önemli olanı başa yaz."))

    if kind == "image":
        if "extreme close-up" in low and ("full body" in low or "full shot" in low or "head to toe" in low):
            out.append(("HATA", "Çelişen kamera ifadesi: extreme close-up ile full body aynı karede olmaz."))

    if kind == "video":
        moves = sum(1 for p in MOVE_WORDS if re.search(p, low))
        if moves == 0 and "static" not in low and "locked-off" not in low:
            out.append(("UYARI", "Kamera cümlesi yok. Yazmazsan kamerayı model seçer; hareketi ya da 'locked-off static camera' yaz."))
        if moves > 1:
            out.append(("UYARI", f"{moves} kamera hareketi var. Bir çekimde en fazla bir hareket seç."))
        thens = len(re.findall(r"\b(then|after that|afterwards|and finally)\b", low))
        if thens >= 2:
            out.append(("UYARI", "Ardışık birden çok olay var. Bir çekim, bir aksiyon: olayları ayrı çekimlere böl."))
        if not re.search(r"\b(slow|slowly|smooth|fast|quick|gentle|calm|energetic|steady)\b", low):
            out.append(("BİLGİ", "Hız/tempo belirtilmemiş (slow, smooth, energetic...)."))

    if len(names) >= 2:
        if re.search(r"(^|[.;:]\s*|\band\s+|\bthen\s+)(she|he|they)\b", low):
            out.append(("UYARI", "İki karakterli sahnede aksiyon zamirle başlıyor (she/he/they). "
                                  "Her aksiyonu isimle bir karaktere bağla."))
        if not re.search(r"\b(left|right)\b", low):
            out.append(("UYARI", "Kadrajdaki yerler yok. Her karakterin solda mı sağda mı olduğunu yaz."))

    if kind == "edit":
        if "keep" not in low and "unchanged" not in low:
            out.append(("HATA", "Koruma cümlesi yok. Sona 'Keep everything else exactly the same.' ekle."))
        change_part = low.split("keep")[0]
        if len(re.findall(r"\b(and|also|plus)\b|,", change_part)) >= 2 or change_part.count(".") >= 2:
            out.append(("UYARI", "Birden çok değişiklik olabilir. Her komutta tek değişiklik; her adımdan sonra kontrol."))

    return out


# ---------------------------------------------------------------------------
# Film / çekim listesi (07)
# ---------------------------------------------------------------------------
def continuity_checks(spec: dict) -> list[str]:
    notes = []
    shots = spec.get("shots", [])
    seen_pos: dict[str, str] = {}
    for i, s in enumerate(shots, 1):
        for k, v in s.get("positions", {}).items():
            if k in seen_pos and seen_pos[k] != v:
                notes.append(f"Çekim {i}: {k} '{v}' tarafında, önceki çekimlerde '{seen_pos[k]}'. 180 derece kuralı bozuluyor.")
            seen_pos.setdefault(k, v)
        if len(s.get("actions", {})) >= 2 and len(s.get("positions", {})) < 2:
            notes.append(f"Çekim {i}: İki karakter var ama konumları yazılmamış.")
        mv = term("move", s.get("move"))
        if sum(1 for p in MOVE_WORDS if re.search(p, mv.lower())) > 1:
            notes.append(f"Çekim {i}: Birden çok kamera hareketi.")
        for k, act in s.get("actions", {}).items():
            if len(re.findall(r"\bthen\b", act.lower())) >= 2:
                notes.append(f"Çekim {i}: {k} için birden çok ardışık olay; çekimi böl.")
        if s.get("duration", 4) > 8:
            notes.append(f"Çekim {i}: {s['duration']} sn uzun; taslağı 4–5 sn tut.")
    if shots:
        first = tr_lower(shots[0].get("scale", ""))
        if first and "geniş" not in first and "wide" not in first:
            notes.append("Ölçek ritmi: İlk çekim geniş değil. Önce mekânı, sonra duyguyu göstermeyi düşün.")
    if not spec.get("global", {}).get("light"):
        notes.append("Global ışık yok. Aynı ışık/hava cümlesi her başlangıç karesinde tekrar etmeli.")
    return notes


def build_film(spec: dict, image_model: str, video_model: str) -> str:
    title = spec.get("title", "Sahne")
    lines = [f"# {title}", ""]
    chars = spec.get("characters", {})
    if chars:
        lines += ["## Kimlik kartları", ""]
        for k, c in chars.items():
            lines += [f"**{c['name']}**", "", "```", identity_card(c), "```", "",
                      "Karakter sayfası prompt'u:", "", "```", sheet_prompt(c), "```", ""]
    lines += ["## Çekim listesi", "", "| # | Plan | Hareket | Aksiyon | Süre |", "|---|---|---|---|---|"]
    for i, s in enumerate(spec.get("shots", []), 1):
        plan = " · ".join(x for x in (s.get("scale"), s.get("angle")) if x)
        lines.append(f"| {i} | {plan} | "
                     f"{s.get('move', '')} | {s.get('summary', '')} | {s.get('duration', 4)} sn |")
    lines.append("")
    for i, s in enumerate(spec.get("shots", []), 1):
        v = build_video(spec, s, video_model)
        lines += [f"## Çekim {i} · {s.get('summary', '')}", "",
                  f"**Başlangıç karesi** · {image_model} · varsa karakter/ürün referans görsellerini ekle", "",
                  "```", build_start_frame(spec, s, image_model), "```", "",
                  f"**Video** · {video_model} · {s.get('duration', 4)} sn · taslak (düşük çözünürlük)", "",
                  "```", v["prompt"], "```", ""]
        if v["negative"]:
            lines += ["Negatif alan:", "", "```", v["negative"], "```", ""]
        issues = [f"{lvl}: {msg}" for lvl, msg in lint(v["prompt"], "video", [c["name"] for c in chars.values()
                                                                          if c["name"].lower() in v["prompt"].lower()])]
        if issues:
            lines += ["Lint:", ""] + [f"- {x}" for x in issues] + [""]
    notes = continuity_checks(spec)
    lines += ["## Süreklilik kontrolü", ""]
    lines += [f"- {n}" for n in notes] if notes else ["- Sorun bulunmadı: konumlar, hareket sayısı ve ölçek ritmi tutarlı."]
    lines += ["", "## Üretim sırası", "",
              "1. Karakter/ürün referans sayfalarını üret ve kontrol et (bütün görünüşlerde ayırt edici detaylar aynı mı?).",
              "2. Her başlangıç karesini referans sayfalarını vererek üret.",
              "3. Kareleri seç ve gerekiyorsa tek değişiklikli komutlarla düzelt.",
              "4. Her kareyi kendi video prompt'uyla taslak olarak canlandır (düşük çözünürlük, 4–5 sn).",
              "5. Sadece onaylanan çekimleri final kalitede yeniden üret, sonra kurguya diz."]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
MODELS_TEXT = """GÖRSEL karar ağacı
  1. Görselde okunacak metin var mı?               -> gpt-image
  2. Düzenleme ya da karakteri taşıma mı?          -> nano-banana
  3. Tarz/estetik keşfi mi (moodboard)?            -> midjourney
  4. Fotoğraf gerçekliğinde sahne/ürün mü?         -> seedream | flux

VİDEO karar ağacı
  1. Ses/diyalog lazım mı?                         -> veo
  2. Gerçekçi insan hareketi, hızlı ucuz taslak?   -> kling
  3. Çoklu referans, çok çekimli sahne?            -> seedance
  4. Fikir denemesi, B-roll                        -> herhangi biri (text-to-video)

Ayrıntılı profil kuralları: references/03-model-profilleri.md
"""


TARIF_DIR = Path(__file__).resolve().parents[1] / "assets" / "tarifler"


def recipes() -> dict[str, str]:
    out = {}
    for f in sorted(TARIF_DIR.glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        out[f.stem] = data.get("_tarif", "")
    return out


def load(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def print_lint(issues):
    if not issues:
        print("✓ Kurallara göre sorun bulunmadı.")
    for lvl, msg in issues:
        print(f"[{lvl}] {msg}")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="studyo", description="Stüdyo: görsel ve video prompt yönetmeni")
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("card", help="Kimlik kartı + karakter sayfası prompt'u")
    c.add_argument("spec"); c.add_argument("--char")

    i = sub.add_parser("image", help="Görsel prompt'u")
    i.add_argument("spec"); i.add_argument("--model", default="generic", choices=IMAGE_MODELS)
    i.add_argument("--camera-first", action="store_true")

    v = sub.add_parser("video", help="Tek çekim video prompt'u")
    v.add_argument("spec"); v.add_argument("--shot", type=int, default=1)
    v.add_argument("--model", default="generic", choices=VIDEO_MODELS)

    f = sub.add_parser("film", help="Çekim listesi + başlangıç kareleri + video prompt'ları")
    f.add_argument("spec"); f.add_argument("--image-model", default="nano-banana", choices=IMAGE_MODELS)
    f.add_argument("--video-model", default="generic", choices=VIDEO_MODELS); f.add_argument("--out")

    e = sub.add_parser("edit", help="Tek değişiklikli düzenleme komutu")
    e.add_argument("change"); e.add_argument("--keep")

    l = sub.add_parser("lint", help="Prompt teşhisi")
    l.add_argument("text"); l.add_argument("--kind", default="image", choices=["image", "video", "edit"])
    l.add_argument("--chars", default="")

    vo = sub.add_parser("vocab", help="Türkçe terim -> prompt ifadesi")
    vo.add_argument("kind", nargs="?", choices=list(VOCAB))

    sub.add_parser("models", help="Karar ağacı")
    n = sub.add_parser("new", help="Hazır senaryodan proje dosyası iskeleti")
    n.add_argument("recipe", nargs="?"); n.add_argument("--list", action="store_true")
    sub.add_parser("formats", help="Platform oran ön ayarları")

    a = p.parse_args(argv)
    if a.cmd == "card":
        spec = load(a.spec)
        keys = [a.char] if a.char else list(spec.get("characters", {}))
        for k in keys:
            ch = spec["characters"][k]
            print(f"## {ch['name']}\n\nKimlik kartı:\n{identity_card(ch)}\n\nKarakter sayfası:\n{sheet_prompt(ch)}\n")
    elif a.cmd == "image":
        spec = load(a.spec)
        out = build_image(spec, a.model, a.camera_first)
        print(out); print()
        names = [spec["characters"][k]["name"] for k in spec["image"].get("characters", []) if k in spec.get("characters", {})]
        print_lint(lint(out, "image", names))
    elif a.cmd == "video":
        spec = load(a.spec)
        shot = spec["shots"][a.shot - 1]
        r = build_video(spec, shot, a.model)
        print(r["prompt"])
        if r["negative"]:
            print(f"\nNegatif alan: {r['negative']}")
        print()
        names = [spec["characters"][k]["name"] for k in shot.get("actions", {}) if k in spec.get("characters", {})]
        print_lint(lint(r["prompt"], "video", names))
    elif a.cmd == "film":
        md = build_film(load(a.spec), a.image_model, a.video_model)
        if a.out:
            Path(a.out).write_text(md, encoding="utf-8"); print(f"Yazıldı: {a.out}")
        else:
            print(md)
    elif a.cmd == "edit":
        out = build_edit(a.change, a.keep)
        print(out); print(); print_lint(lint(out, "edit"))
    elif a.cmd == "lint":
        names = [n.strip() for n in a.chars.split(",") if n.strip()]
        print_lint(lint(a.text, a.kind, names))
    elif a.cmd == "vocab":
        for k in [a.kind] if a.kind else VOCAB:
            print(f"\n[{k}]")
            for t, en in VOCAB[k].items():
                print(f"  {t:<24} {en}")
    elif a.cmd == "models":
        print(MODELS_TEXT)
    elif a.cmd == "formats":
        for k, (r, d) in FORMATS.items():
            print(f"  {k:<16} {r:<7} {d}")
    elif a.cmd == "new":
        rs = recipes()
        if a.list or not a.recipe:
            for k, d in rs.items():
                print(f"  {k:<14} {d}")
            return 0
        if a.recipe not in rs:
            print(f"Bilinmeyen tarif: {a.recipe}. Liste için: new --list", file=sys.stderr)
            return 2
        print((TARIF_DIR / f"{a.recipe}.json").read_text(encoding="utf-8"), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
