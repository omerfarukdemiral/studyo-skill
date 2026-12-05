# 11 · Görselden prompt çıkarma

Kullanıcı bir görsel paylaşıp "bunun gibisini istiyorum", "bu tarzda yap" ya da "bu fotoğrafın prompt'u ne olurdu?" dediğinde bu dosyayı kullan.

## Adımlar

1. **Görseli beş katmana ayır.** Her katman için gördüğünü somut terimlerle yaz:
   - **Özne:** Kim/ne, görünüş, kıyafet/malzeme, eylem.
   - **Ortam:** Mekân, nesneler, arka plan.
   - **Işık:** Yön (soldan, arkadan), sertlik (yumuşak/sert gölge), renk sıcaklığı, günün saati.
   - **Kamera:** Plan ölçeği, açı, lens tahmini (perspektif bozulması geniş açıyı, sıkışmış arka plan telefotoyu gösterir), alan derinliği.
   - **Stil:** Fotoğraf mı, illüstrasyon mu, 3D mi; film greni, renk paleti, doku.
   - **Kompozisyon:** Öznenin kadrajdaki yeri, boşluk, çizgiler.
2. **Kullanıcıya neyi koruyup neyi değiştireceğini sor** (tek soru): "Stili mi alalım, kompozisyonu mu, ikisini birden mi? Özne ne olsun?"
3. **Prompt'u yaz.** Korunan katmanları birebir aktar, değişenleri kullanıcının isteğiyle doldur.
4. **Referans görsel destekleyen modelde** prompt'a ek olarak görseli stil/kompozisyon referansı vermeyi öner (Midjourney `--sref`, Nano Banana / Seedream'de referans görsel).

## Çıktı biçimi

```
**Görselin anatomisi**
Özne: … · Ortam: … · Işık: … · Kamera: … · Stil: … · Kompozisyon: …

**Çekim kartı · <ad>**
<prompt>
```

## Dikkat

- Görseldeki kişiyi tanımlamaya çalışma ve gerçek kişinin kimliğini prompt'a yazma. Kişiyi genel hatlarıyla tarif et ("a man in his thirties with short dark hair").
- Görsel bir sanatçının ya da markanın tanınır eseriyse birebir kopyasını değil, tekniğini ve ruhunu taşıyan özgün bir prompt yaz (08).
- Görselde metin varsa bu metni tırnak içinde aktar ve doğruluğunu kullanıcıya sor.
