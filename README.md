# Stüdyo · Görsel ve video prompt yönetmeni

Ne istediğini Türkçe anlat; Stüdyo kullandığın görsel ya da video aracına hazır, kopyalanabilir İngilizce prompt'u yazsın. Claude için bir Agent Skill.

**Sayfa ve indirme:** https://omerfarukdemiral.github.io/studyo-skill/

> Semih'e, Stüdyo 2.0'ın ardından. İyi çekimler. — Ömer

## Neler yapar?

| İş | Örnek |
|---|---|
| Ürün fotoğrafı | "Seramik kupam için beyaz fonda e-ticaret fotoğrafı" |
| Sosyal medya, kapak, afiş | "Kafem için aynı tonda 5 Instagram gönderisi" |
| Yemek, mekân, portre, maskot, illüstrasyon | "Menemen için menü fotoğrafı" |
| Video | "Bu ürün fotoğrafını 5 saniyelik videoya çevir" |
| Kısa film, çekim listesi, iki karakter | "Aynı karakterle 4 çekimlik tanıtım filmi" |
| Düzenleme | "Arka planı beyaz yap, geri kalan aynı kalsın" |
| Prompt düzeltme ve görselden prompt | "Bu prompt neden kötü?", "bu fotoğrafın benzerini yaz" |
| Model seçimi | "Bunun için hangi aracı kullanayım?" |

Desteklenen araçlar: Nano Banana, GPT Image, Midjourney, Seedream, FLUX, Veo, Kling, Seedance; listede olmayan araçlar için genel kurallar.

## Kurulum

- **Claude.ai:** [studyo.skill](https://omerfarukdemiral.github.io/studyo-skill/studyo.skill) dosyasını indir, Ayarlar → Yetenekler bölümünden yükle, kod yürütmeyi aç.
- **Claude Code:** `git clone https://github.com/omerfarukdemiral/studyo-skill && cp -r studyo-skill/studyo ~/.claude/skills/studyo`
- **Gemini Gem / Custom GPT:** `studyo/SKILL.md` talimat, `studyo/references/*.md` bilgi dosyası olarak eklenir. Komut satırı aracı orada çalışmaz.

## Komut satırı aracı

Python 3.9+, bağımlılık yok. Claude kod çalıştırabildiğinde bu aracı kendisi kullanır.

```bash
S=studyo/scripts/studyo.py
python $S new --list                       # 15 hazır senaryo
python $S new urun > kupa.json             # senaryodan proje dosyası
python $S image kupa.json --model seedream # görsel prompt'u
python $S film  film.json --image-model nano-banana --video-model kling --out film.md
python $S edit  "Make the background pure white" --keep "the mug"
python $S lint  "<prompt>" --kind image|video|edit
python $S formats                          # platform oranları
```

Proje dosyasında Türkçe terim kullanılabilir: `"scale": "yakın plan"`, `"light": "stüdyo yumuşak"`, `"aspect": "instagram-dikey"`.

Örnek çıktılar: [ürün videosu](ornekler/urun-videosu.md) · [kısa film](ornekler/kisa-film-sablon.md) · [iki karakter](ornekler/ilk-karsilasma.md) · [yağmurda atölyeye](ornekler/yagmurda-atolyeye.md)

## Yapı

```
studyo/                 kurulan skill klasörü
  SKILL.md              iş akışı ve çıktı biçimi
  references/           01–11: anatomi, kamera, modeller, tutarlılık, düzenleme,
                        video, sahne, sorumlu kullanım, kontrol, senaryolar, görselden prompt
  scripts/studyo.py     kuralların kod karşılığı
  assets/tarifler/      15 hazır senaryo (proje dosyası)
  assets/ornekler/      çok çekimli örnek projeler
docs/                   PRD, yetenek haritası, ilk deneme rehberi
site/ + tools/          tanıtım sayfası (GitHub Actions ile yayınlanır)
tests/                  python -m unittest discover tests
```

Modeller değiştiğinde güncellenecek tek dosya: `studyo/references/03-model-profilleri.md`.

## Lisans

MIT
