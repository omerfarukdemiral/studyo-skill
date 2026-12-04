# Stüdyo · Görsel ve video prompt yönetmeni

Stüdyo 2.0 eğitiminin (Modül 1 Görsel, Modül 2 Video) bütün tekniklerini tek bir Agent Skill'de toplar. Türkçe anlatırsın; skill hedef modele hazır, kopyalanabilir İngilizce prompt'u, gerekçesini ve kontrol listesini verir.

> Semih'e, Stüdyo 2.0'ın ardından. İyi çekimler. — Ömer

**📖 Kullanım rehberi: https://omerfarukdemiral.github.io/studyo-skill/**

## Neler yapar?

- **Sahne tarifi:** Beş katman (özne, ortam, ışık, kamera, stil) ve dört alışkanlık
- **Kamera dili:** Plan, açı, lens, kompozisyon, hareket; Türkçe terimden İngilizce ifadeye
- **Model seçimi ve biçimi:** Nano Banana, GPT Image, Midjourney, Seedream, FLUX, Veo, Kling, Seedance
- **Tutarlılık:** Kimlik kartı, karakter sayfası, referanslı sahne
- **Düzenleme:** Tek değişiklik + koruma cümlesi
- **Video:** Değişimi yazan prompt, bir çekim bir aksiyon, küçük hareketler, Veo ses satırı
- **Sahne kurma:** Çekim listesi, başlangıç kareleri, süreklilik raporu, iki karakter ve 180 derece kuralı
- **Teşhis:** Eğitimdeki kurallara göre lint

Ayrıntılar: [Yetenek haritası](docs/yetenek-haritasi.md) · [PRD](docs/PRD.md) · [İlk deneme rehberi](docs/semih-ilk-deneme.md)

## Kurulum

**Claude.ai:** [Releases](../../releases) sayfasından `studyo.skill` dosyasını indir, Ayarlar → Yetenekler bölümünden yükle (organizasyonun izin veriyorsa). Kod yürütmeyi aç.

**Claude Code:**
```bash
git clone <bu repo> && cp -r studyo-skill/studyo ~/.claude/skills/studyo
```

**Gemini Gem / Custom GPT:** `studyo/SKILL.md` talimat olarak, `studyo/references/*.md` bilgi dosyası olarak eklenir. Komut satırı aracı çalışmaz; kurallar aynı şekilde uygulanır.

## Komut satırı aracı

Python 3.9+, bağımlılık yok.

```bash
S=studyo/scripts/studyo.py
python $S models                                  # karar ağacı
python $S vocab move                              # Türkçe terim → prompt ifadesi
python $S card  studyo/assets/ornekler/ilk-karsilasma.json
python $S image studyo/assets/ornekler/defne-yagmurda.json --model gpt-image
python $S video studyo/assets/ornekler/ilk-karsilasma.json --shot 2 --model veo
python $S film  studyo/assets/proje-sablonu.json --image-model nano-banana --video-model kling --out film.md
python $S edit  "Change her raincoat color to emerald green" --keep "Defne and the desk"
python $S lint  "They pick up the drawings. She gives him one." --kind video --chars Defne,Kerem
```

Kendi projen için `studyo/assets/proje-sablonu.json` dosyasını kopyala. Değerler Türkçe olabilir: `"scale": "orta plan"`, `"move": "geri takip"`, `"light": "altın saat"`.

Hazır çıktılar: [Yağmurda atölyeye](ornekler/yagmurda-atolyeye.md) · [İlk karşılaşma](ornekler/ilk-karsilasma.md) · [Balat'ta lodos (şablon)](ornekler/balat-lodos-sablon.md)

## Yapı

```
studyo/                 skill klasörü (kurulan kısım)
  SKILL.md              iş akışı ve çıktı biçimi
  references/           01–09: eğitimin bilgi tabanı
  scripts/studyo.py     kuralların kod karşılığı
  assets/               proje şablonu, Defne ve Kerem örnekleri
docs/                   PRD, yetenek haritası, ilk deneme rehberi
site/                   kullanım rehberi sayfası (GitHub Actions ile Pages'e yayınlanır)
tools/build_site.py     sayfayı ve studyo.skill paketini derler
ornekler/               araçla üretilmiş örnek çekim listeleri
tests/                  python -m unittest discover tests
```

## Güncelleme

Modeller hızla değişir. Model bilgisinin tamamı tek dosyada: `studyo/references/03-model-profilleri.md`. Yeni bir sürüm çıktığında sadece orayı güncelle.

## Lisans

MIT
