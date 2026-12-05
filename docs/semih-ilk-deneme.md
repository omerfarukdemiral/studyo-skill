# Semih için ilk deneme: 15 dakikada karakterden üç çekimlik sahneye

Bu rehber skill'i ilk kez kullanırken izlenecek yol. Tek bir iş istiyorsan (ör. ürün fotoğrafı) doğrudan ne istediğini yazman yeterli; aşağıdaki akış çok adımlı bir video projesi içindir. Sırayla git; her adımda ne yazacağın ve neyi kontrol edeceğin hazır.

## 0. Kurulum (2 dk)

- **Claude.ai:** `studyo.skill` dosyasını Ayarlar → Yetenekler bölümünden yükle (organizasyonun izin veriyorsa). Sohbette kod yürütme açık olsun.
- **Claude Code:** `studyo/` klasörünü `~/.claude/skills/studyo/` olarak kopyala.

İlk mesaj:
> Stüdyo skill'ini kullanarak bana kendi karakterimle üç çekimlik kısa bir sahne kurdur. Görsel için Nano Banana, video için Kling kullanacağım.

## 1. Karakter kartı (3 dk)

Skill sana 2–3 ayırt edici detay soracak. Örnek cevap:
> Selin, 30 yaşında seramik sanatçısı. Kısa siyah küt saç, burnunda küçük bir hızma, kil lekeli lacivert önlük, beyaz gömlek.

Çıktı: kimlik kartı cümlesi + karakter sayfası prompt'u.

**Yap:** Karakter sayfasını Nano Banana'da üret.
**Kontrol:** Dört görünüşte saç, hızma, önlük aynı mı? Değilse skill'e "yan görünüşte önlük kaybolmuş" de; tek değişiklikli düzenleme komutu verecek.

## 2. Çekim listesi (3 dk)

> Selin atölyesinde çömlek çarkında bir kâse yapıyor, kâse çöküyor, gülüp yeniden başlıyor. Sakin, sıcak, öğleden sonra ışığı.

Skill üç satırlık liste verecek (ör. geniş → orta → detay) ve her çekim için iki kart: başlangıç karesi + video.

**Kontrol:** Her satırda tek aksiyon ve en fazla bir kamera hareketi var mı? Işık cümlesi üç karede de aynı mı?

## 3. Başlangıç kareleri (4 dk)

Karakter sayfasını referans görsel olarak ekleyip üç kareyi Nano Banana'da üret. Beğenmediğin bir ayrıntı olursa:
> 2. karede eller fazla bulanık, düzelt.

Skill tek bir düzenleme komutu verir: `Make her hands on the clay sharp and in focus. Keep everything else exactly the same.`

## 4. Video taslakları (3 dk)

Her kareyi kendi video prompt'uyla Kling'de **düşük çözünürlükte** canlandır. Negatif alanı skill'in verdiği satırla doldur.

**Kontrol:** Kamera istenen hareketi yaptı mı? Ölçek sabit kaldı mı? Selin'in yüzü ve önlüğü korundu mu?

## 5. Değerlendirme

Sonucu tarif et ya da kareyi paylaş:
> 3. çekimde kamera dolly yapacaktı ama zoom gibi oldu.

Skill kontrol listesine göre değerlendirip daraltılmış tek bir yeni prompt önerir.

## Komut satırıyla aynı akış

```bash
python studyo/scripts/studyo.py new film > selin.json   # değerleri değiştir
python studyo/scripts/studyo.py card selin.json
python studyo/scripts/studyo.py film selin.json --image-model nano-banana --video-model kling --out selin-film.md
python studyo/scripts/studyo.py lint "<kendi prompt'un>" --kind video --chars Selin
```

## Kusursuz deneme için beş kural

1. Kartı kelimesi kelimesine kullan; eş anlamlı kelime yok.
2. Önce görseli mükemmelleştir; video en pahalı adım.
3. Bir çekim, bir aksiyon, bir kamera hareketi.
4. Düzeltirken tek değişiklik + koruma cümlesi.
5. Her taslaktan sonra kontrol listesi; final kaliteye sadece onaylanan çekim.
