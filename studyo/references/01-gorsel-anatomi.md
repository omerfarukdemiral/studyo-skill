# 01 · Görsel prompt anatomisi

## Temel fikir

`a woman drawing` yazan kişi saçı, kıyafeti, mekânı, ışığı ve stili modele bırakmıştır. Model boşlukları kendi "ortalamasıyla" doldurur ve sonuç stok fotoğrafa benzer. Prompt yazmak, bu kararları modelden geri almaktır.

Model görselleri açıklamalarla eşleştirerek öğrendi. Bu yüzden **fotoğrafçıların ve illüstratörlerin kullandığı dil** işe yarar; övgü sözcükleri ("muhteşem", "masterpiece") yaramaz.

## Beş katman, beş soru

| Katman | Soru | İçerik | Örnek |
|---|---|---|---|
| **Özne** | Kim, ne yapıyor? | Görünüş, kıyafet, eylem | `curly copper-red hair, sketching in a sketchbook` |
| **Ortam** | Nerede? | Mekân, nesneler, şehir | `art studio in Karaköy, window with a view of Galata Tower` |
| **Işık** | Ne zaman, nasıl aydınlık? | Saat, yön, renk | `golden hour, warm rim light on her hair` |
| **Kamera** | Nereden bakıyoruz? | Plan, açı, lens, alan derinliği | `medium shot, eye level, 35mm lens, shallow depth of field` |
| **Stil** | Hangi malzemeyle? | Fotoğraf, suluboya, 3D, çizgi roman | `shot on Kodak Portra 400 film` |
| *(Metin)* | Görselde yazı var mı? | Tırnak içinde, yazı tipiyle | `a poster reads "İstanbul Çizim Günleri" in bold hand-lettered type` |

Kural: Önce **ne** olduğunu, sonra **nasıl göründüğünü** yaz.

### Zayıf ve güçlü prompt

Zayıf:
> güzel kızıl saçlı bir kız resim çiziyor, çok estetik, ultra gerçekçi, 8k, masterpiece, bulanık olmasın

Sorunları: ölçülemeyen sıfatlar, etkisiz eski etiketler, olumsuz ifade, eksik katmanlar (nerede, ne zaman, nereden).

Güçlü:
> Defne, a 28-year-old illustrator with curly copper-red hair, freckles, tortoiseshell glasses, mustard-yellow raincoat, sketching in a sketchbook, at a wooden desk in her art studio in Karaköy, window with a view of Galata Tower. Golden hour sunlight, warm rim light on her hair. Medium shot, eye level, 35mm lens, shallow depth of field, shot on Kodak Portra 400 film.

Her cümle bir karar veriyor, hiçbiri boşa yazılmamış.

## Işık sözlüğü: ışık sahnenin duygusudur

| Duygu | İfade |
|---|---|
| Sıcak, nostaljik | `golden hour sunlight, warm rim light` |
| Gizemli, şehirli | `rainy blue hour, neon reflections` |
| Sakin, dingin | `soft overcast morning light` |
| Kontur | `rim light` |
| Arkadan | `backlight` |
| Sert, belgesel | `harsh midday sun, hard shadows` |
| Samimi | `candlelight` |
| Dramatik portre | `Rembrandt lighting` |

Işığın **yönünü** de söyle: `from the left window`, `behind her`.

## Stil sözlüğü: malzeme + teknik + doku

| Stil | İfade |
|---|---|
| Film fotoğraf | `shot on Kodak Portra 400 film, natural grain` |
| Suluboya | `loose watercolor illustration, visible paper texture, soft color bleeds` |
| 3D animasyon | `stylized 3D animated film still, soft subsurface skin` |
| Çizgi roman | `graphic novel panel, bold ink lines, flat halftone colors` |

Yaşayan bir sanatçının adını yazmak yerine tekniğini tarif et: hem etik hem de sonuç daha kontrollü.

## Dört alışkanlık

### 1. Sıfat yerine somut tarif

| Yerine | Böyle yaz |
|---|---|
| güzel ışık | `golden hour light from the left window` |
| şık kıyafet | `mustard-yellow raincoat over a white t-shirt` |
| etkileyici mekân | `art studio in Karaköy with a Galata view` |

"Güzel ışık" yazınca model kendi favorisini (çoğunlukla gün batımı) seçer.

### 2. Yasaklamak yerine tarif et

| Yerine | Böyle yaz |
|---|---|
| insan olmasın | `deserted street at dawn, shutters closed` |
| bulanık olmasın | `sharp focus, crisp details` |
| karanlık olmasın | `bright, sunlit afternoon` |

Güncel modeller `no people` ifadesini çoğu zaman anlıyor; ama olumlu tarif boşluğa bir sebep ve atmosfer verir. Bazı modellerde `no X` yazmak X'i sahneye çağırabilir. Negatif ayrı bir alansa (Kling, bazı FLUX arayüzleri, Midjourney `--no`) yasakları oraya koy, ana prompt'a değil.

### 3. Görseldeki metni tırnak içinde yaz

```
A poster on the wall reads "İstanbul Çizim Günleri" in bold hand-lettered type.
```
- Kısa tut: 1–5 kelime.
- Yazı tipini tarif et: bold, hand-lettered, serif, condensed sans.
- Türkçe karakterleri her seferinde kontrol et. Büyük harfe çeviren modeller "İ"yi "I" yapabiliyor.
- Metin önemliyse GPT Image ile başla.

### 4. Önemli olanı başa yaz

Model genellikle baştaki kelimelere daha çok ağırlık verir. Uzun prompt'ta sona kalan özne küçülür ya da kaybolur.

- Özne sonda (zayıf): `A cobblestone street in Galata with cafés, cats sleeping on the steps, Galata Tower at the end, and a woman in a yellow raincoat.`
- Özne başta (güçlü): `Defne in a mustard-yellow raincoat walking down a cobblestone street in Galata, cafés and sleeping cats around her, Galata Tower at the end.`

**Çatışma çözümü:** "Özne başa" ve "kamera cümlesi başa" kuralları çakışabilir. Kural: Varsayılan olarak özne başta. Sahnenin asıl fikri kamera ise (dramatik alt açı, kuş bakışı, öznel çekim) ya da model bir önceki denemede açıyı görmezden geldiyse kamera cümlesi başa geçer.

### Bonus: İngilizce yaz

Çoğu model İngilizce prompt'ta daha tutarlı. Kullanıcı Türkçe anlatır, sen İngilizceye çevirirsin. Görselde görünecek Türkçe metin tırnak içinde Türkçe kalır.

## Görsel prompt şablonu

```
[ÖZNE: kim, nasıl görünüyor, ne giyiyor], [EYLEM: ne yapıyor],
[ORTAM: nerede, hangi nesneler var].
[IŞIK: günün saati, ışığın yönü ve rengi].
[KAMERA: çekim ölçeği, açı, lens, alan derinliği].
[STİL: film fotoğrafı / suluboya / 3D / çizgi roman].
[METİN: görselde yazacaksa "tırnak içinde"].
```

Uzunluk: 40–90 kelime çoğu model için yeterli. 120 kelimeyi aşan prompt'larda sona kalan bilgi zayıflar.
