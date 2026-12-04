# 06 · Video prompt'u

Görsel bir anı anlatır; video o anın nasıl değiştiğini anlatır. Görsel prompt'ta isimler ağır basar, video prompt'ta **fiiller**: kim ne yapıyor, nasıl yapıyor ve kamera ne yapıyor?

| Görsel prompt | Video prompt |
|---|---|
| `Defne on a rainy Galata street at blue hour, holding a sketchbook.` | `Defne runs toward camera, laughing, hair bouncing. The camera moves backward at her pace.` |

## Beş katmanlı video prompt'u

| Katman | Soru | Not |
|---|---|---|
| **Kamera** | Hareket, yön, hız | Tek hareket (02) |
| **Özne** | Kim? | Görselden başlıyorsan kısa tut; kare zaten gösteriyor |
| **Aksiyon** | Ne yapıyor, nasıl? | Tek ana fiil |
| **Ortam ve fizik** | Yağmur, saç, kumaş, ışık nasıl hareket ediyor? | Küçük hareketler sahneye hayat verir |
| **Tempo ve stil** | Sakin mi, enerjik mi? Sinematik mi, belgesel mi? | |

Örnek (mini filmin 2. çekimi):
```
Tracking shot: the camera moves backward at her pace as Defne runs toward camera through the rain, laughing, protecting her sketchbook under her raincoat, hair bouncing, raindrops streaking past. Cinematic, realistic motion.
```

## Kural: Bir çekim, bir aksiyon

4–5 saniyeye dört olay sığmaz; model bazılarını atlar, bazılarını karıştırır.

Zayıf: `Defne runs through the rain, enters her studio, dries her hair, sits at her desk and starts drawing.`

Güçlü: her olay ayrı çekim:
1. Çok geniş plan: yağmurda yokuşu koşarak çıkıyor.
2. Orta plan: kameraya doğru koşuyor, gülüyor.
3. Yakın plan: atölyeye girip saçını silkeliyor.
4. Orta plan: masaya oturup çizmeye başlıyor.

Ölçü: 4–5 saniyelik çekimde **bir ana aksiyon** ve **en fazla bir kamera hareketi**. Kısa bir "sonra" kabul edilebilir (`looks up, smiles, then goes back to sketching`), üç ayrı mekân/olay kabul edilemez.

## Küçük hareketleri yaz

Yazmadığın ayrıntıların nasıl hareket edeceğine model karar verir.

| Ayrıntı | Prompt'ta |
|---|---|
| Saç | `shakes the water from her curly hair` |
| Gözlük | `wipes droplets off her glasses` |
| Yüz | `smiles softly` |
| Arka plan | `rain keeps falling in the street behind her` |
| Kumaş | `her raincoat flaps in the wind` |
| Işık | `neon reflections flicker on the wet glass` |

## Metinden mi, görselden mi?

| Yol | Ne zaman |
|---|---|
| **Text-to-video** | Hızlı fikir denemesi, karakterin önemli olmadığı sahneler, B-roll. Model kendi karakterini hayal eder. |
| **Image-to-video** | Tekrar eden karakter, marka, ürün; kompozisyonu kontrol etmek istediğin her çekim. Yüz, kıyafet, ışık kareden gelir. |

Image-to-video'da prompt **sadece değişimi** anlatır; özneyi, ortamı ve ışığı kare zaten anlatıyor.

- Zayıf: `She moves.` → Model ne yapacağını bilmiyor; hareket rastgele ya da çok az.
- Güçlü: `Defne looks up from her drawing toward the rainy window, smiles, then goes back to sketching. Rain streaks down the glass, neon reflections flicker. Slow push-in.`

## Başlangıç ve bitiş karesi

Model iki kare arasındaki hareketi çizer.
- **Ne işe yarar:** Geçişler, dönüşümler, iki mekânı birleştiren tek çekim.
- **Nerede:** Kling, Veo ve Seedance gibi modellerde "end frame" seçeneği (Kling Turbo'da olmayabilir).
- **Dikkat:** İki kare birbirinden çok farklıysa model yolu uydurur. Işık ve karakter aynı kalsın; iki kareyi aynı kimlik kartı ve aynı ışık cümlesiyle üret.

## Ses (Veo)

Veo sesi de üretebilir. Ses satırını en sona ekle:
```
Audio: heavy rain on cobblestones, footsteps splashing, distant tram bell, no music.
Defne laughs and says: "Yetiştim!"
```
- Diyalog kısa olsun (4 saniyede en fazla bir cümle).
- Konuşanı adıyla belirt.
- Ses modülü (Modül 3) bu temelin üstüne gelecek: müzik, seslendirme, mix.

## Video prompt şablonu

```
[KAMERA: hareket, yön, hız]
[ÖZNE: kim; görselden başlıyorsan kısa]
[AKSİYON: tek ana fiil, nasıl yapıyor]
[ORTAM ve FİZİK: saç, kumaş, yağmur, ışık nasıl hareket ediyor]
[TEMPO ve STİL: sakin / enerjik, sinematik / belgesel]
[SES (Veo): ortam sesi, diyalog]
[İKİ KARAKTER: her birine isim, kadrajdaki yer (sol/sağ) ve kendi aksiyonu]
```

## Maliyet disiplini

Bütün hareket denemelerini taslakta yap (düşük çözünürlük, 4–5 sn). Final kaliteye sadece onaylanan çekimi gönder. Eğitimdeki bütün videolar 480p, 4 saniyelik taslaktır.
