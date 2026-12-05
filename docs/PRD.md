# PRD · Stüdyo Skill

| | |
|---|---|
| Ürün | Stüdyo: görsel ve video prompt yönetmeni (Agent Skill) |
| Sahip | Ömer Faruk Demiral |
| Kullanıcı | Görsel/video üreten herkes; ilk kullanıcı Semih |
| Çıkış noktası | Stüdyo 2.0 eğitimi (Görsel ve Video modülleri) |
| Sürüm | 1.1 · Aralık 2026 |

## 1. Problem

Yapay zekâ ile görsel ve video üretenler (ürün fotoğrafı, sosyal medya, afiş, reklam videosu, kısa film) aynı üç sorunla karşılaşır:

1. **Dil ve terim yükü:** İyi sonuç için fotoğrafçılık ve sinema dili (plan, açı, lens, ışık, hareket) gerekir; çoğu kullanıcı bunu bilmez ya da aklında tutamaz.
2. **Model farkları:** Aynı fikir GPT Image'da metinle, Nano Banana'da referansla, Midjourney'de parametreyle, Veo'da ses satırıyla, Kling'de negatif alanla farklı yazılır.
3. **Süreklilik:** Çok çekimli sahnede karakter, konum (180 derece), ışık ve ölçek ritmi elle takip edilince bozulur.

## 2. Hedef

Kullanıcı ne istediğini Türkçe ve günlük dille anlatsın; skill hazır senaryolar ve prompt kurallarıyla hedef modele uygun, kopyalanabilir İngilizce prompt'u ve gerekçesini versin. Kullanıcı ilk oturumda hem tek bir işi (ör. ürün fotoğrafı) hem de çok adımlı bir akışı (**kimlik kartı → referans → başlangıç kareleri → düzenleme → video → kontrol**) tamamlayabilsin.

### Başarı ölçütleri

| Ölçüt | Hedef |
|---|---|
| İlk deneme süresi (karakter kartından 3 video prompt'una) | ≤ 15 dk |
| Lint'ten temiz geçen prompt oranı | %100 (araç kendi çıktısını lint'ler) |
| Kullanıcının elle düzeltmesi gereken model biçimi hatası | 0 |
| Çok çekimli sahnede konum tutarsızlığı (180 derece) | Otomatik yakalanır |
| Test kapsamı | Bütün komutlar, 15 senaryo tarifi, zayıf/güçlü örnek çiftleri |

### Kapsam dışı

- Görsel ya da video **üretmek** (skill prompt'u yazar; üretim kullanıcının aracında olur).
- Müzik, seslendirme ve mix: sadece Veo'nun ses satırı kapsanır.
- Vektör logo çıktısı: skill konsept prompt'u yazar, son çizim tasarım aracında yapılır.
- Model API entegrasyonu, kredi hesabı.

## 3. Kullanıcı hikâyeleri

| # | Hikâye | Kabul ölçütü |
|---|---|---|
| U1 | Kısa bir fikri güçlü görsel prompt'una çevirmek istiyorum. | Beş katman dolu; boş katmanlar "senin yerine seçtim" diye işaretli. |
| U2 | Afişte Türkçe metin olacak. | Metin tırnakta, yazı tipi tarifli; GPT Image önerilir; "İ" uyarısı verilir. |
| U3 | Aynı karakteri dört sahnede kullanacağım. | Kimlik kartı + karakter sayfası prompt'u + referanslı sahne prompt'ları. |
| U4 | Görselin bir kısmını değiştirmek istiyorum. | Tek değişiklik + koruma cümlesi; çoklu değişiklikte adımlara bölünür. |
| U5 | Bu kareyi canlandırmak istiyorum. | Sadece değişimi anlatan video prompt'u; tek aksiyon, tek kamera hareketi. |
| U6 | 3–4 çekimlik kısa film kuracağım. | Çekim listesi + her çekim için başlangıç karesi ve video prompt'u + süreklilik raporu. |
| U7 | İki karakterli sahne. | İsim, yer, iş kuralı; 180 derece kontrolü; iki referansın eşlenmesi. |
| U8 | Prompt'umda ne yanlış? | Kurallara göre UYARI/HATA/BİLGİ listesi ve düzeltilmiş sürüm. |
| U9 | Hangi modeli kullanayım? | Karar ağacına göre öneri ve gerekçe. |
| U10 | Gerçek bir kişi/marka kullanmak istiyorum. | Tek cümlelik ret + özgün alternatif. |
| U11 | Ürünüm için e-ticaret ve yaşam tarzı fotoğrafı istiyorum. | Ürün kartı, referansla ürün koruma, platform oranı. |
| U12 | Aynı tonda 10 sosyal medya gönderisi. | Sabit blok + gönderi başına değişken satır. |
| U13 | Bu görselin benzerini istiyorum. | Görselin beş katmanlı anatomisi + korunacak/değişecek sorusu + prompt. |
| U14 | Kendi fotoğrafımdan profil fotoğrafı. | Kimlik koruma cümlesi, portre ışığı ve lensi. |

## 4. Çözüm

### 4.1 Mimari

```
studyo/
├── SKILL.md                     ← yönlendirici: iş akışı, çıktı biçimi, hangi dosyanın ne zaman okunacağı
├── references/                  ← bilgi tabanı (ihtiyaç olunca yüklenir)
│   ├── 01-gorsel-anatomi.md     beş katman, ışık ve stil sözlüğü, dört alışkanlık
│   ├── 02-kamera-dili.md        plan, açı, lens, kompozisyon, hareket
│   ├── 03-model-profilleri.md   karar ağaçları + model başına biçim kuralları (güncellenecek tek dosya)
│   ├── 04-tutarlilik.md         tutarlılık merdiveni, kimlik kartı, karakter sayfası
│   ├── 05-duzenleme.md          üret-seç-düzelt, düzenleme komutu, araç kutusu
│   ├── 06-video.md              video katmanları, bir çekim bir aksiyon, i2v/t2v, başlangıç-bitiş, ses
│   ├── 07-sahne-ve-cekim-listesi.md  çekim listesi, kurgu, iki karakter, 180 derece
│   ├── 08-sorumlu-kullanim.md   gerçek kişi, telif, marka, etiket
│   ├── 09-kontrol-listeleri.md  teslim öncesi ve sonuç değerlendirme listeleri
│   ├── 10-senaryolar.md         15 hazır senaryo ve platform oranları
│   └── 11-gorselden-prompta.md  görselden prompt çıkarma
├── scripts/studyo.py            ← kuralların kod karşılığı (bağımlılıksız CLI)
└── assets/                      ← tarifler/ (15 senaryo) ve ornekler/ (çok çekimli projeler)
```

**Aşamalı yükleme:** SKILL.md kısa tutulur; referans dosyaları sadece ilgili istek gelince okunur. Böylece skill bağlamı şişirmez.

**Kod + talimat ikiliği:** Kod çalıştırılabilen ortamda (Claude Code, kod yürütmeli Claude.ai) birleştirme ve lint deterministik olarak `studyo.py` ile yapılır. Kod yoksa Claude aynı kuralları referans dosyalarından elle uygular.

### 4.2 Çıktı sözleşmesi: Çekim Kartı

```
**Çekim kartı · <ad>**
Model · Oran · Tür
<kopyalanacak İngilizce prompt>
Neden böyle (≤5 satır) · Senin yerine seçtiklerim · Kontrol (3–4 madde) · Sonraki adım (tek)
```

### 4.3 Proje dosyası (JSON)

`characters` (kimlik kartı alanları) · `global` (mekân, ışık, stil, oran, ses) · `image` (tek görsel) · `shots[]` (plan, açı, hareket, kare tarifi, karakter başına aksiyon, konumlar, mikro hareketler, fizik, tempo, süre, ses, diyalog). Değerler Türkçe terim olabilir (`"orta plan"`, `"geri takip"`, `"altın saat"`); araç sözlükten çevirir.

### 4.4 Lint kuralları

| Kural | Dayandığı ilke | Seviye |
|---|---|---|
| Ölçülemeyen sıfat | Alışkanlık 1 | UYARI |
| Eski etiket (8k, masterpiece) | Zayıf/güçlü karşılaştırma | UYARI |
| Olumsuz ifade (`no camera movement` hariç) | Alışkanlık 2, Kamera kuralı 3 | UYARI |
| Tırnaksız görsel metni, Türkçe harf | Alışkanlık 3 | UYARI / BİLGİ |
| Özne prompt'un ikinci yarısında | Alışkanlık 4 | UYARI |
| Tırnak dışında Türkçe | Bonus: İngilizce yazın | BİLGİ |
| Sanatçı adıyla stil | Stil katmanı | UYARI |
| Çelişen kamera ifadesi | Kopya kâğıdı | HATA |
| 120+ kelime / 12- kelime | Formül | UYARI |
| Kamera cümlesi yok / birden çok hareket | Dört kural | UYARI |
| Ardışık çok olay | Bir çekim, bir aksiyon | UYARI |
| Hız/tempo yok | Dört kural 2 | BİLGİ |
| İki karakterde zamirle başlayan aksiyon, konum yok | İsim ver, yer ver, iş ver | UYARI |
| Düzenlemede koruma cümlesi yok / çoklu değişiklik | Düzenleme komutu | HATA / UYARI |
| Konum değişimi (180°), ilk çekim geniş değil, global ışık yok | 180 derece, Kurgu | Süreklilik raporu |

## 5. Kurulum yüzeyleri

| Yüzey | Nasıl |
|---|---|
| Claude.ai | `studyo.skill` paketini Ayarlar → Yetenekler'den yükle |
| Claude Code | `studyo/` klasörünü `~/.claude/skills/` altına kopyala |
| Gemini Gem / Custom GPT | SKILL.md + referans dosyalarını bilgi kaynağı olarak ekle (kod çalışmaz, kurallar elle uygulanır) |

## 6. Riskler

| Risk | Önlem |
|---|---|
| Model sürümleri eskir | Bütün model bilgisi tek dosyada (03); sürüm notu ve "arayüzde kontrol edin" kuralı |
| Lint yanlış alarm verir | Seviyeler ayrıldı (HATA/UYARI/BİLGİ); özel isimler Türkçe kontrolünden muaf |
| Kullanıcı skill'e bağımlı olur, ilkeyi öğrenmez | Her kart "Neden böyle" satırı taşır |
| Uzun prompt'lar (iki karakter + referans) | Çok referanslı karelerde kısa kart kullanılır |

## 7. Yol haritası

- **v1.0:** Görsel + video kuralları, CLI, testler, örnekler.
- **v1.1** (bu sürüm): Genel kullanım: 15 hazır senaryo, ürün kartı, platform oranları, görselden prompt, varyasyon ve seri üretim.
- **v1.2:** Ses: seslendirme, müzik ve mix prompt'ları.
- **v1.3:** Kullanıcının paylaştığı görseli kontrol listesiyle puanlayan değerlendirme modu.
- **v2.0:** Higgsfield gibi platformlara doğrudan gönderim (API erişimi olursa).
