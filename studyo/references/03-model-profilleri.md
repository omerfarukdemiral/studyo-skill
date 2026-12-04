# 03 · Model seçimi ve model profilleri

> Sürüm notu: Bu profiller Stüdyo 2.0 eğitiminin hazırlandığı döneme (Aralık 2026) göredir. Modeller hızla güncellenir. Sürüm numarası değişse de **aile davranışı** genelde korunur; emin olmadığın özelliği "aracın arayüzünde kontrol edin" diye işaretle. Bu dosya skill'in güncellenecek tek yeridir.

## Görsel: karar ağacı

1. Görselin içinde **okunacak bir metin** var mı (afiş, menü, infografik)? → **GPT Image**
2. Var olan bir görseli **düzenliyor** ya da bir **karakteri** sahneden sahneye mi taşıyorsun? → **Nano Banana**
3. Henüz **tarzı ve estetiği** mi arıyorsun (moodboard, ilham)? → **Midjourney**
4. **Fotoğraf gerçekliğinde** sahne ya da ürün görseli mi lazım? → **Seedream** ya da **FLUX**

Her işe tek model yetmez: önce işi tanımla, sonra modeli seç. Tipik zincir: Midjourney'de stil → Nano Banana'da karakterle sahne → GPT Image'da afiş metni → upscale.

## Video: karar ağacı

1. Klipte **ses** (ortam sesi, diyalog) üretilmesi mi gerekiyor? → **Veo**
2. **Gerçekçi insan hareketi**, hızlı ve ucuz taslak mı? → **Kling** (Turbo sürümü taslak için)
3. **Çoklu referans** (görsel, video, ses) ya da çok çekimli sahne mi? → **Seedance**
4. Sadece fikir denemesi, karakter önemsiz, B-roll → herhangi biri, metinden video (text-to-video)

Eğitimdeki tek denemelik karşılaştırmada aynı kare ve aynı prompt'la: Veo kamera hızını prompt'a en yakın tuttu, Kling'de karakter kameradan hızlı gidip kadraj yakın plana kaydı, Seedance saç ve koşu hareketinde en canlıydı. Tek denemeyle genelleme yapma; aynı model bir sonraki denemede farklı sonuç verebilir.

## Erişim

| Model | Güçlü alan | Nereden |
|---|---|---|
| Nano Banana (Google) | Konuşarak düzenleme, referans birleştirme, karakter tutarlılığı | Gemini, AI Studio, Higgsfield |
| GPT Image (OpenAI) | Metin ve tipografi, talimata uyum, afiş, infografik | ChatGPT, Higgsfield |
| Midjourney | Estetik, stil keşfi, stil referansı | midjourney.com |
| Seedream (ByteDance) | Fotoğrafik gerçekçilik, yüksek çözünürlük, çoklu referans | Higgsfield |
| FLUX (Black Forest Labs) | Fotoğraf kalitesi, açık ekosistem, ince kontrol | Higgsfield, BFL |
| Veo (Google) | Kendi sesini üretme (ortam, diyalog) | Gemini, Google Flow, Higgsfield |
| Kling | Gerçekçi insan hareketi; Turbo hızlı ve ucuz | Kling uygulaması, Higgsfield |
| Seedance (ByteDance) | Referanslarla çalışma, çok çekimli sahne | Higgsfield, ByteDance araçları |

**Doğrudan araç** (Gemini, ChatGPT, Midjourney): tek model, sohbet içinde çalışma, aylık abonelik.
**Platform** (Higgsfield vb.): birçok model tek yerde, tek kredi sistemi; görseli doğrudan videoya taşıyabilirsin.

---

## Profil kuralları (prompt'u modele uyarlarken)

### `nano-banana`
- Doğal dil, tam cümleler. Sohbet içinde adım adım düzenlemeye uygun.
- Referans görsel eklendiyse prompt'un başında söyle ve korunacakları say:
  `Use the attached character sheet as the reference for Defne; keep her face, hair, glasses and outfit identical to the reference.`
- Birden çok referansta her görselin kimi temsil ettiğini yaz: `DEFNE (first reference image) … KEREM (second reference image) …`
- Düzenlemede her komutta tek değişiklik + `Keep everything else exactly the same.`
- Dikkat: Metni büyük harfe çevirirken Türkçe "İ"yi "I" yapabiliyor. Metin kritikse GPT Image.

### `gpt-image`
- Talimata uyumu yüksek; uzun ve yapılandırılmış tarifleri iyi izler.
- Metni tırnak içinde, yazı tipiyle ve konumuyla yaz: `A small poster on the wall clearly reads "İstanbul Çizim Günleri" in bold hand-lettered type.`
- Türkçe karakterlerde eğitimde en başarılı model.
- ChatGPT içinde konuşarak düzenleme yapılabilir; koruma cümlesini yine ekle.

### `midjourney`
- Kısa, imgesel ifadeler iyi çalışır; parametreler prompt'un **sonuna** gelir.
- `--ar 16:9` (oran), `--sref <url>` (stil referansı), `--no <şey>` (negatif, yasak burada olur, ana metinde değil), `--stylize <değer>`.
- Karakter referansı parametresi sürüme göre değişti; kullanılan sürümün karakter/omni referans özelliğini arayüzde kontrol et.
- Uzun metin ve tipografi için zayıf; metin gerekiyorsa GPT Image.

### `seedream`
- Fotoğrafik, yüksek çözünürlük; çoklu referansla iyi çalışır.
- Kamera ve ışık tarifini fotoğraf terimleriyle yaz (lens, film stoku, ışık yönü).
- Eğitimde ışık huzmeleri en sinematik buradaydı, afiş metni küçük kaldı: metni büyük istiyorsan boyutunu yaz (`large poster filling a third of the wall`).

### `flux`
- Fotoğraf kalitesi yüksek, doğal dil.
- Negatif prompt'a güvenme; yasak yerine olumlu tarif kullan.
- Eğitimde saç tarife göre daha turuncu çıktı: renkleri somut yaz (`copper-red, not orange` yerine `deep copper-red like an old penny`).

### `veo`
- Video prompt'u + **ses satırı**. Diyalog tırnak içinde, konuşanın adıyla: `Defne says softly: "Yağmur başladı."`
- Ortam sesini ayrıca yaz: `Audio: heavy rain on cobblestones, distant tram bell, no music.`
- Ses istemiyorsan ses kapalı üret ya da `Audio: ambient rain only, no dialogue.` yaz.
- Başlangıç ve bitiş karesi destekler.

### `kling`
- Gerçekçi insan hareketi. Prompt'ta tek ana aksiyon ve tek kamera hareketi.
- Yasakları ana prompt'a değil **ayrı negatif alana** yaz (`blurry, distorted hands, extra fingers` gibi).
- Turbo sürümünde bitiş karesi olmayabilir; sadece başlangıç karesiyle çalış.
- Karakter hızlı hareket ediyorsa kameranın ona yetişmesini açıkça iste: `the camera keeps the same distance, she stays in a medium shot`.

### `seedance`
- Çoklu referansla ve çok çekimli sahnelerle güçlü.
- Platform referans etiketi kullanıyorsa (ör. `@Image1`) karakter adını etikete bağla: `Defne (@Image1) … Kerem (@Image2) …`
- Düşük çözünürlüklü taslak için uygun (eğitimdeki tüm taslaklar 480p, 4 sn).

### `generic`
- Model bilinmiyorsa: beş katman, İngilizce, özne başta, metin tırnakta, yasak yok, tek değişiklik.

## Maliyet merdiveni

1. **Görsel:** Karakter, kompozisyon ve ışık burada çözülür. En ucuz ve en hızlı adım.
2. **Taslak video:** Düşük çözünürlük, en kısa süre. Aksiyon ve kamera doğru mu?
3. **Final:** Sadece onaylanan çekim; yüksek çözünürlük, gerekiyorsa daha uzun süre ve ses.

Kredi fiyatları platforma ve plana göre değişir; kullanıcı sorarsa güncel fiyatı aracın sayfasından kontrol etmesini söyle.
