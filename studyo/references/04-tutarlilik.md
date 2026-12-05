# 04 · Karakter tutarlılığı

## Sorun

Model hafıza tutmaz; her üretim sıfırdan başlar. `A young woman with red hair and a yellow coat` + dört farklı sahne yazıldığında denemede: gözlük hiçbirinde yoktu, saç hiçbirinde kıvırcık değildi, kıyafet her sahnede farklıydı (yağmurluk, yün palto, kaban).

## Tutarlılık merdiveni

| Basamak | Ne | Emek | Benzerlik |
|---|---|---|---|
| 1. Kimlik kartı | Aynı tarif cümlesi her prompt'ta | ●○○○ | ●●○○ |
| 2. Karakter sayfası | Önden, yandan, arkadan, yakın plan; tek görselde | ●●○○ | ●●○○ |
| 3. Referans görseli | Karakter sayfasını her yeni sahneye referans olarak ekle | ●●○○ | ●●●○ |
| 4. Karakter eğitimi | Yüzlerce görsel gerekiyorsa modeli karaktere özel eğit (Higgsfield Soul ID vb.) | ●●●● | ●●●● |

Çoğu iş için ilk üç basamak birlikte yeterli.

## Basamak 1: Kimlik kartı nasıl yazılır?

Şablon:
```
[isim], [yaş] [meslek]
+ saç: [renk] + [doku] + [uzunluk]
+ yüz: [1–2 ayırt edici detay]
+ aksesuar: [imza obje]
+ kıyafet: [renk] + [parça]
```

Defne'nin kartı:
```
Defne, a 28-year-old Turkish woman illustrator with voluminous curly copper-red shoulder-length hair, light freckles, round tortoiseshell glasses, wearing a mustard-yellow raincoat over a white t-shirt
```

Kurallar:
- **Kelimesi kelimesine kopyala.** Eş anlamlı kullanma: `mustard-yellow` ≠ `yellow`.
- **2–3 ayırt edici detay seç.** Modeller bunları yakalar: gözlük, çiller, kıvırcık saç.
- **Sahne değişir, kart değişmez.** Kartı bir notta sakla, her prompt'un başına yapıştır.
- **Kısa sürüm** videoda ve başlangıç karesinden üretirken kullanılır: `Defne (curly copper-red hair, tortoiseshell glasses, mustard-yellow raincoat)`.

## Basamak 2: Karakter sayfası

```
Character reference sheet of [kimlik kartı]. Front view, side view, back view and a close-up portrait, full body, neutral standing pose, plain light gray background, even studio lighting.
```

Üretilen sayfayı kontrol et: dört görünüşte saç, gözlük ve kıyafet aynı mı? Değilse sayfayı düzelt, sonra devam et. Sayfa ileride bütün sahnelerin kaynağıdır.

## Basamak 3: Referansla sahne

Prompt kalıbı:
```
[kimlik kartı] + [sahne] + [kamera] + keep her face, hair, glasses and outfit identical to the reference
```
Karakter sayfasını referans görsel olarak ekle (Nano Banana, Seedream, GPT Image).

## İkinci karakter

İki karakteri **renk ve siluet** olarak birbirinden ayır; model de izleyici de karıştırmaz.

Kerem'in kartı:
```
Kerem, a 31-year-old Turkish man who runs a vinyl record shop in Karaköy, with dark brown wavy hair and a short trimmed beard, wearing an olive-green wool coat over a cream knit sweater
```

- Defne: bakır kızılı kıvırcık saç ↔ Kerem: koyu kahve dalgalı saç, sakal
- Defne: hardal sarısı ↔ Kerem: zeytin yeşili

Her karakter için ayrı kart ve ayrı karakter sayfası. İki referansı birlikte verirken hangi görselin kim olduğunu yaz (07).

## Video tutarlılığı

Video modeli bir karakteri saniyeler boyunca korur, ama **çekimler arasında korumaz**. Tutarlılığı görsel aşamasında kur:

Karakter kartı → her çekim için ayrı başlangıç karesi (hepsi kartı referans alır) → her kare kendi video prompt'uyla canlanır.

Videoyu karakterden değil, kareden başlat.
