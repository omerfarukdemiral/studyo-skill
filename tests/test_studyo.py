"""Stüdyo CLI testleri. Çalıştır: python -m unittest discover tests"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "studyo" / "scripts"))
import studyo as s  # noqa: E402

EX = ROOT / "studyo" / "assets" / "ornekler"


def load(name):
    return json.loads((EX / name).read_text(encoding="utf-8"))


def levels(issues):
    return [lvl for lvl, _ in issues]


class Sozluk(unittest.TestCase):
    def test_turkce_terim_cevrilir(self):
        self.assertEqual(s.term("scale", "Orta Plan"), "medium shot")
        self.assertEqual(s.term("angle", "kuş bakışı"), "bird's-eye view, top-down")
        self.assertIn("backward", s.term("move", "geri takip"))

    def test_sozlukte_olmayan_aynen_kalir(self):
        self.assertEqual(s.term("light", "moonlight through blinds"), "moonlight through blinds")


class KimlikKarti(unittest.TestCase):
    def test_defne_karti_egitimdekiyle_ayni(self):
        d = load("defne-yagmurda.json")["characters"]["defne"]
        self.assertEqual(
            s.identity_card(d),
            "Defne, a 28-year-old Turkish woman illustrator with voluminous curly copper-red shoulder-length "
            "hair, light freckles, round tortoiseshell glasses, wearing a mustard-yellow raincoat over a white t-shirt")

    def test_karakter_sayfasi(self):
        d = load("defne-yagmurda.json")["characters"]["defne"]
        self.assertTrue(s.sheet_prompt(d).startswith("Character reference sheet of Defne"))


class Gorsel(unittest.TestCase):
    def setUp(self):
        self.spec = load("defne-yagmurda.json")

    def test_ozne_basta(self):
        p = s.build_image(self.spec, "generic")
        self.assertTrue(p.startswith("Defne"))

    def test_kamera_basa_alinabilir(self):
        p = s.build_image(self.spec, "generic", camera_first=True)
        self.assertTrue(p.startswith("Medium shot"))

    def test_metin_tirnakta(self):
        p = s.build_image(self.spec, "gpt-image")
        self.assertIn('"İstanbul Çizim Günleri"', p)

    def test_midjourney_parametresi(self):
        spec = json.loads(json.dumps(self.spec))
        spec["image"]["avoid"] = ["text artifacts"]
        p = s.build_image(spec, "midjourney")
        self.assertTrue(p.endswith("--ar 4:3 --no text artifacts"))

    def test_referans_koruma_cumlesi(self):
        spec = json.loads(json.dumps(self.spec))
        spec["image"]["references"] = True
        p = s.build_image(spec, "nano-banana")
        self.assertTrue(p.startswith("Use the attached character sheet as the reference for Defne"))

    def test_temiz_prompt_lint_hatasi_vermez(self):
        p = s.build_image(self.spec, "gpt-image")
        self.assertNotIn("UYARI", levels(s.lint(p, "image", ["Defne"])))
        self.assertNotIn("HATA", levels(s.lint(p, "image", ["Defne"])))


class Video(unittest.TestCase):
    def test_kamera_once_tek_hareket(self):
        spec = load("defne-yagmurda.json")
        p = s.build_video(spec, spec["shots"][1], "generic")["prompt"]
        self.assertTrue(p.startswith("Medium shot, tracking shot"))
        self.assertNotIn("UYARI", levels(s.lint(p, "video", ["Defne"])))

    def test_veo_ses_satiri(self):
        spec = load("defne-yagmurda.json")
        p = s.build_video(spec, spec["shots"][3], "veo")["prompt"]
        self.assertIn("Audio: soft rain on the window", p)

    def test_kling_negatif_alan_ayri(self):
        spec = load("defne-yagmurda.json")
        r = s.build_video(spec, spec["shots"][0], "kling")
        self.assertTrue(r["negative"])
        self.assertNotIn("blurry", r["prompt"])

    def test_iki_karakter_isim_ve_yer(self):
        spec = load("ilk-karsilasma.json")
        p = s.build_video(spec, spec["shots"][1], "generic")["prompt"]
        self.assertIn("Defne, on the left in the yellow raincoat", p)
        self.assertIn("Kerem, on the right in the green coat", p)

    def test_seedance_etiketleri_sabit(self):
        spec = load("ilk-karsilasma.json")
        p = s.build_video(spec, spec["shots"][2], "seedance")["prompt"]
        self.assertTrue(p.startswith("Defne is @Image1. Kerem is @Image2."))


class Lint(unittest.TestCase):
    def test_zayif_prompt(self):
        weak = "güzel kızıl saçlı bir kız resim çiziyor, çok estetik, ultra gerçekçi, 8k, masterpiece, bulanık olmasın"
        msgs = " ".join(m for _, m in s.lint(weak))
        for k in ["güzel", "estetik", "8k", "masterpiece", "Olumsuz"]:
            self.assertIn(k, msgs)

    def test_cok_hareket(self):
        issues = s.lint("Slow pan and zoom in while the camera orbits around Defne, slowly.", "video", ["Defne"])
        self.assertTrue(any("kamera hareketi var" in m for _, m in issues))

    def test_muglak_iki_karakter(self):
        amb = "They pick up the drawings. She gives him one and he smiles at her, then she looks at him and laughs."
        msgs = " ".join(m for _, m in s.lint(amb, "video", ["Defne", "Kerem"]))
        self.assertIn("zamirle", msgs)
        self.assertIn("solda mı sağda mı", msgs)

    def test_no_camera_movement_serbest(self):
        issues = s.lint("Locked-off static camera, no camera movement. Defne slowly smiles.", "video", ["Defne"])
        self.assertFalse(any("Olumsuz" in m for _, m in issues))

    def test_celisen_kamera(self):
        self.assertIn("HATA", levels(s.lint("Extreme close-up, full body shot of Defne in a studio, golden hour light, film photo.")))

    def test_metin_tirnaksiz(self):
        issues = s.lint("Defne in her studio, a poster on the wall reads Istanbul Drawing Days, golden hour, medium shot, film.")
        self.assertTrue(any("tırnak" in m for _, m in issues))


class Duzenleme(unittest.TestCase):
    def test_koruma_cumlesi(self):
        p = s.build_edit("change her raincoat color to emerald green")
        self.assertEqual(p, "Change her raincoat color to emerald green. Keep everything else exactly the same.")
        self.assertEqual(s.lint(p, "edit"), [])

    def test_coklu_degisiklik_uyarisi(self):
        issues = s.lint("Add a cat, make it night, and add a poster. Keep everything else exactly the same.", "edit")
        self.assertTrue(any("tek değişiklik" in m for _, m in issues))


class Film(unittest.TestCase):
    def test_film_markdown(self):
        md = s.build_film(load("defne-yagmurda.json"), "nano-banana", "kling")
        self.assertEqual(md.count("**Başlangıç karesi**"), 4)
        self.assertIn("| 1 | çok geniş plan | vinç iniş |", md)

    def test_180_derece_kurali(self):
        spec = load("ilk-karsilasma.json")
        spec["shots"][3]["positions"] = {"defne": "right", "kerem": "left"}
        notes = s.continuity_checks(spec)
        self.assertTrue(any("180" in n for n in notes))

    def test_sablon_calisir(self):
        spec = json.loads((ROOT / "studyo" / "assets" / "tarifler" / "film.json").read_text(encoding="utf-8"))
        self.assertIn("Başlangıç karesi", s.build_film(spec, "nano-banana", "veo"))
        self.assertEqual(s.continuity_checks(spec), [])


TARIF = ROOT / "studyo" / "assets" / "tarifler"


class Tarifler(unittest.TestCase):
    def test_her_tarif_lintten_hatasiz_gecer(self):
        names = s.recipes()
        self.assertGreaterEqual(len(names), 15)
        for name in names:
            spec = json.loads((TARIF / f"{name}.json").read_text(encoding="utf-8"))
            chars = [c["name"] for c in spec.get("characters", {}).values()]
            if "image" in spec:
                p = s.build_image(spec, "gpt-image")
                self.assertNotIn("HATA", levels(s.lint(p, "image", chars)), name)
                self.assertNotIn("UYARI", levels(s.lint(p, "image", chars)), (name, s.lint(p, "image", chars)))
            for shot in spec.get("shots", []):
                p = s.build_video(spec, shot, "veo")["prompt"]
                self.assertNotIn("UYARI", levels(s.lint(p, "video", chars)), (name, s.lint(p, "video", chars)))

    def test_urun_referans_cumlesi(self):
        spec = json.loads((TARIF / "urun-yasam.json").read_text(encoding="utf-8"))
        p = s.build_image(spec, "nano-banana")
        self.assertTrue(p.startswith("Use the attached product photo as the reference for the mug"))
        self.assertIn("Aspect ratio 4:5", p)

    def test_kendi_fotografi(self):
        spec = json.loads((TARIF / "portre.json").read_text(encoding="utf-8"))
        self.assertIn("keep the person's face and identity", s.build_image(spec, "nano-banana"))

    def test_format_on_ayari(self):
        self.assertEqual(s.aspect_of("Hikaye"), "9:16")
        self.assertEqual(s.aspect_of("instagram-dikey"), "4:5")
        self.assertEqual(s.aspect_of("3:2"), "3:2")

    def test_midjourney_format(self):
        spec = json.loads((TARIF / "kapak.json").read_text(encoding="utf-8"))
        self.assertTrue(s.build_image(spec, "midjourney").endswith("--ar 16:9"))

    def test_metin_boslugu_yanlis_alarm_vermez(self):
        issues = s.lint("Close-up of hands on clay, empty space at the top for text, warm light, editorial photo, 4:5 crop.")
        self.assertFalse(any("tırnak" in m for _, m in issues))


class Cli(unittest.TestCase):
    def test_komutlar(self):
        for argv in (["models"], ["vocab", "move"], ["lint", "a test"],
                     ["image", str(EX / "defne-yagmurda.json"), "--model", "flux"],
                     ["video", str(EX / "ilk-karsilasma.json"), "--shot", "1", "--model", "veo"],
                     ["card", str(EX / "ilk-karsilasma.json")], ["formats"], ["new", "--list"],
                     ["new", "urun"]):
            self.assertEqual(s.main(argv), 0)


if __name__ == "__main__":
    unittest.main()
