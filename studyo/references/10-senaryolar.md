# 10 · Hazır senaryolar

Her senaryo için: hangi katman öne çıkar, önerilen model, iskelet prompt ve sık yapılan hata. İskeletteki `[köşeli]` yerleri doldur; katman kuralları 01, 02 ve 06'daki gibi uygulanır. CLI karşılığı: `python scripts/studyo.py new <tarif>`.

## Platform ve oran

| Kullanım | Oran | Not |
|---|---|---|
| Instagram gönderi (dikey) | 4:5 | Akışta en çok alan kaplayan oran |
| Instagram / TikTok hikâye, Reels, Shorts | 9:16 | Üst %15 ve alt %20'de arayüz öğeleri var; özneyi ortaya al |
| Kare gönderi, ürün kataloğu | 1:1 | |
| YouTube kapak, sunum, web hero | 16:9 | Kapakta metin için bir yarıyı boş bırak |
| LinkedIn / X görseli | 1.91:1 ya da 16:9 | |
| Afiş, baskı | 2:3 ya da 3:4 | Kenarda kesim payı bırak: `generous margins` |
| Sinematik video | 16:9 ya da 2.39:1 | |

Oranı modelin kendi ayarından seç (Midjourney `--ar`, diğerlerinde arayüz). Ayar yoksa prompt'un sonuna yaz.

---

## Görsel

### Ürün fotoğrafı · e-ticaret (`urun`)
- **Öne çıkan katman:** Işık ve malzeme. Ürünün dokusu (mat seramik, fırçalanmış alüminyum, keten) somut yazılır.
- **Model:** Seedream / FLUX (gerçekçilik), ürün elde varsa Nano Banana (referansla).
- **İskelet:**
  ```
  Product photo of [ürün: renk, malzeme, biçim], [konum: centered on a seamless light gray background].
  Soft diffused studio lighting from the upper left, subtle soft shadow beneath, gentle reflection on the surface.
  [Close-up / three-quarter view], 100mm macro lens, sharp focus on the texture, deep focus.
  Clean commercial product photography.
  ```
- **Gerçek ürünün kendisi gerekiyorsa:** Ürünün fotoğrafını referans ver ve `keep the product's shape, color, logo and proportions exactly as in the reference` yaz. Ürünü baştan ürettirme; logo ve oranlar bozulur.
- **Sık hata:** Logo ya da ürün üzerindeki yazıyı modele uydurtmak. Yazı kritikse ya referans ver ya da yazıyı sonradan ekle.

### Ürün fotoğrafı · yaşam tarzı (`urun-yasam`)
- Ürün bir kullanım anında: `on a wooden breakfast table next to a croissant, morning window light`.
- Ürünü kadrajın en net noktasına koy, gerisi `shallow depth of field` ile yumuşasın.
- Elde tutulan ürünlerde eller bozulabilir: `a hand holding the mug from the side, relaxed natural fingers` gibi el pozisyonunu yaz ya da eli kadraj dışında bırak.

### Sosyal medya gönderisi (`sosyal`)
- **Önce oranı sabitle** (4:5 ya da 9:16), sonra kompozisyonu ona göre kur: dikeyde özne ortada, metin için üstte ya da altta boşluk (`empty space at the top for text`).
- Metni görselin içine yazdıracaksan kısa tut (1–5 kelime), GPT Image kullan. Uzun metni tasarım aracında ekle.
- **Seri gönderilerde** tutarlılık için sabit blok kullan: aynı renk paleti, aynı ışık ve aynı stil cümlesi her gönderide kelimesi kelimesine tekrar eder (04).

### YouTube kapağı / thumbnail (`kapak`)
- Tek, büyük, okunaklı özne. Ölçek: `close-up` ya da `medium close-up`. İfade abartılı ve net: `surprised expression, wide eyes`.
- Yüksek kontrast ve doygun renk: `bold saturated colors, strong contrast, clean background`.
- Metin için kadrajın bir yarısını boş bırak: `subject on the right third, empty left half`. Yazıyı modele değil, tasarım aracına bırak.

### Afiş / etkinlik / davetiye (`afis`)
- **Model:** GPT Image (metin), stil keşfi için önce Midjourney.
- Hiyerarşiyi tarif et: `large headline at the top reads "…" in bold condensed sans-serif; smaller line below reads "…"`.
- En fazla 2–3 metin bloğu. Tarih/saat gibi bilgiyi her zaman kontrol et; hatalıysa düzenleme komutuyla sadece metni düzelt.

### İnfografik / şema (`infografik`)
- Modele veri uydurtma. İçerikte yer alacak her rakamı ve etiketi tırnak içinde yaz.
- Düzeni tarif et: `three vertical sections, each with an icon, a number and a short label`.
- Çok veri varsa görsel modeli yerine grafik/tasarım aracı daha güvenilirdir; bunu kullanıcıya söyle.

### Yemek (`yemek`)
- Işık yandan ya da arkadan: `soft side light from a window, backlight on the steam`.
- Açı yemeğe göre seçilir: pizza, kahvaltı tabağı gibi düz yemekte `top-down flat lay`; burger, pasta gibi katmanlı yemekte `45-degree angle`, içecekte `eye level`.
- Doku kelimeleri işe yarar: `glistening, crispy edges, melted cheese stretching, droplets on the glass`.

### Mekân / iç mimari / emlak (`mekan`)
- Lens: `24mm wide-angle`, dikey çizgiler düz kalsın: `straight vertical lines, two-point perspective`.
- Işık: `bright natural daylight, lights on, warm accent lamps`.
- Gerçek bir mekânı yeniden tasarlıyorsan fotoğrafı referans ver ve `keep the room layout, windows and walls; change only the furniture and colors` yaz.

### Portre / profil fotoğrafı / avatar (`portre`)
- Kullanıcının kendi fotoğrafıyla çalışılıyorsa referans ver ve kimlik korumasını yaz: `keep his face and identity exactly as in the reference photo`.
- Lens 85mm, `soft key light from the left, subtle rim light`, sade arka plan.
- Kurumsal profil fotoğrafında ifadeyi yaz: `confident, approachable slight smile`.
- Başkasının fotoğrafıyla çalışmak için o kişinin izni gerekir (08).

### Logo, ikon, maskot (`maskot`)
- Görsel modeller hızlı **konsept** üretir ama vektör çıktı vermez. Son logoyu bir tasarım aracında yeniden çizmen gerektiğini kullanıcıya söyle.
- Sade tarif: `flat vector-style icon, two colors, thick rounded strokes, centered on a white background, no gradients`.
- Maskot için kimlik kartı (04) yaz ve karakter sayfası üret; sonraki bütün kullanımlar o sayfayı referans alır.
- Başka markaların logosunu ya da maskotunu taklit etme (08).

### Moodboard / konsept keşfi (`moodboard`)
- **Model:** Midjourney.
- Tek prompt yerine **3 varyasyon** ver; her biri tek bir eksende farklılaşsın (renk paleti, dönem, malzeme).
- Beğenilen görseli stil referansı yapıp (`--sref`) seriyi oradan sürdür.

### İllüstrasyon / çocuk kitabı (`illustrasyon`)
- Stil cümlesini malzeme + teknik + doku olarak yaz ve her sayfada kelimesi kelimesine tekrarla: `soft gouache illustration, visible brush texture, warm muted palette`.
- Karakterler için kimlik kartı ve karakter sayfası şart (04).
- Metni görsele yazdırma; sayfa düzeninde ekle.

---

## Video

### Ürün videosu / reklam (`urun-video`)
- **Önce görseli mükemmelleştir** (ürün fotoğrafı tarifi), sonra o kareyi canlandır (image-to-video).
- Ürün videosunda kamera hareketi tek ve yavaş: `slow orbit around the product`, `slow push-in`, `slow tilt up`.
- Fizik detayları satar: `steam rising from the cup`, `water droplets sliding down the bottle`, `fabric moving in a light breeze`.
- Ürün etiketi/logosu hareketle bozulabilir; logolu yüz kameraya dönükse hareketi küçük tut.

### Dikey sosyal video / UGC tarzı (`sosyal-video`)
- 9:16, el kamerası, doğal ışık: `handheld smartphone footage, natural window light, casual authentic feel`.
- İlk saniyede dikkat çekecek bir aksiyon seç; tek çekimde tek aksiyon.
- Konuşan kişi gerekiyorsa Veo ile kısa diyalog (bir cümle). Uzun konuşma için seslendirme ayrı yapılmalı.

### B-roll / atmosfer (`broll`)
- Text-to-video uygundur; karakter tutarlılığı gerekmez.
- Mekân + ışık + tek yavaş hareket: `slow pan across a misty Bosphorus at dawn, ferries in the distance`.
- Birden fazla klip üretip kurguda birleştir; her klipte aynı ışık ve hava cümlesini kullan.

### Konuşan kişi / tanıtım (`konusan`)
- **Model:** Veo (ses ve dudak senkronu).
- `Medium close-up, static camera. [Kişi] looks at the camera and says: "…"` Diyalog 4–8 saniyede bir ya da iki kısa cümle olmalı.
- Ortam sesini ayrıca yaz ve müziği kapat: `Audio: quiet office ambience, no music.` Müzik kurguda eklenir.

### Kısa film / tanıtım filmi (`film`)
- 07'deki çekim listesi akışı: karakter/ürün kartı → başlangıç kareleri → her kare için video.
- 30 saniye ≈ 6–8 çekim × 4–5 sn. Ölçek ritmi genişten yakına gider; ışık bütün karelerde aynı kalır.

### Storyboard (`storyboard`)
- Videoya geçmeden önce çekim listesindeki her satır için tek görsel üret.
- Hızlı ve ucuz bir stil kullan: `rough pencil storyboard sketch, grayscale, simple shapes`. Onaylanınca aynı kompozisyonu gerçekçi stille yeniden üret.
