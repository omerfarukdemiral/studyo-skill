# 07 · Sahne kurmak: çekim listesi, kurgu, iki karakter

Bir film çekimlerin toplamıdır.

## Tutarlılık zinciri

1. **Karakter kartı:** Tek kaynak.
2. **Başlangıç kareleri:** Her çekim için ayrı kare; hepsi kartı (ve karakter sayfasını) referans alır.
3. **Videolar:** Her kare kendi video prompt'uyla canlanır.

## Çekim listesi biçimi

| # | Plan | Hareket | Aksiyon | Süre |
|---|---|---|---|---|
| 1 | Çok geniş plan | Vinç (iniş) | Yokuşu koşarak çıkıyor | 4 sn |
| 2 | Orta plan | Geri takip | Kameraya doğru koşuyor, gülüyor | 4 sn |
| 3 | Yakın plan | El kamerası | Atölyeye girip saçını silkeliyor | 4 sn |
| 4 | Orta plan | Dolly in | Masaya oturup çizmeye başlıyor | 4 sn |

Her satır için iki prompt üretilir: **başlangıç karesi** (görsel modeli) ve **video** (video modeli).

Eğitimdeki "Yağmurda atölyeye" video prompt'ları:
1. `Slow crane down from rooftop height to street level as Defne runs uphill through heavy rain toward the camera, raindrops falling, wet cobblestones shimmering, Galata Tower glowing. Realistic motion.`
2. `Tracking shot: the camera moves backward at her pace as Defne runs toward camera through the rain, laughing, protecting her sketchbook under her raincoat, hair bouncing, raindrops streaking past. Cinematic, realistic motion.`
3. `Close-up, handheld. Defne steps inside out of the rain, shakes the water from her curly hair, wipes droplets off her glasses and smiles softly. Rain keeps falling in the blue street behind her.`
4. `Slow dolly in toward Defne at her desk. She flattens the damp sketchbook page and begins to draw with her pencil; rain streams down the window behind her, warm desk lamp. Calm, intimate.`

## Kurgu: çekimleri bağlayan üç şey

1. **Ölçek ritmi:** Genişten yakına git. Önce mekânı, sonra duyguyu göster.
2. **Hareket yönü:** Karakter bir çekimde kameraya doğru koşuyorsa sonrakinde ters yöne gitmesin. Soldan sağa gidiyorsa hep soldan sağa.
3. **Işık ve hava:** Mavi saat, yağmur, sıcak lamba… Her başlangıç karesinin prompt'unda aynı ışık cümlesini tekrarla.

---

## İki karakter

### Üç yeni sorun

| Sorun | Örnek | Çözüm |
|---|---|---|
| **Kimlik karışması** | Kerem'in sakalı Defne'ye, sarı yağmurluk Kerem'e geçer | Her karakter için ayrı kart, ayrı tarif |
| **Kim ne yapıyor?** | `She gives him one and he smiles at her.` Model tahmin etmek zorunda | Her aksiyonu **isimle** bir karaktere bağla |
| **Kim nerede?** | Bir çekimde solda, sonrakinde sağda | Kadrajdaki yeri **her prompt'ta** yaz |

Kural: **İsim ver, yer ver, iş ver.**

### Adım 1: Başlangıç karesi, iki referans birlikte

Karakter sayfalarını iki ayrı referans görseli olarak ekle ve prompt'ta eşle:
```
DEFNE (first reference image): curly copper-red hair, tortoiseshell glasses, mustard-yellow raincoat.
KEREM (second reference image): dark wavy hair, trimmed beard, olive-green wool coat.
Defne is always on the LEFT, Kerem always on the RIGHT.
[sahne, ışık, kamera]
```

### Adım 2: Video prompt'u

Muğlak:
```
They pick up the drawings. She gives him one and he smiles at her, then she looks at him and laughs.
```
Net:
```
Static medium two-shot. Defne, on the left in the yellow raincoat, gathers her scattered drawings. Kerem, on the right in the green coat, picks up one drawing and hands it to her. Both pause as their hands touch.
```

Başlangıç karesi iki karakteri zaten ayırıyorsa muğlak prompt da "fena değil" sonuç verebilir; ama kimin ne yapacağına model karar verir. Net prompt'ta kararı sen verirsin.

### Adım 3: 180 derece kuralı

İki karakterin arasından hayali bir çizgi geçer. Bütün kameralar bu çizginin **aynı tarafında** kalır. Böylece Defne her çekimde solda, Kerem sağda kalır; omuz üstü ve karşı çekim birbirine bakıyormuş gibi okunur.

- Geniş plan: çizginin önünden.
- Omuz üstü (Defne'nin arkası): kamera Defne'nin arkasında, solda.
- Karşı çekim (Kerem'in arkası): kamera Kerem'in arkasında, sağda.
- Çizgiyi geçen kamera: karakterler yer değiştirmiş gibi görünür. Yasak.

Model bu kuralı bilmez. Konumu her başlangıç karesinin **ve** videonun prompt'unda sen yazarsın.

### "İlk karşılaşma" çekim listesi

| # | Plan | Hareket | Aksiyon |
|---|---|---|---|
| 1 | Geniş plan | Yavaş yaklaşma | Defne sundurmaya sığınıyor, Kerem kapıda |
| 2 | İkili orta plan | Sabit | Çizimleri birlikte topluyorlar |
| 3 | Omuz üstü (Defne'nin arkası) | Sabit | Kerem dükkânının çizimini görüyor |
| 4 | Karşı çekim (Kerem'in arkası) | Sabit | Defne defterini alıp gülümsüyor |

Örnek video prompt'u (3. çekim):
```
Over-the-shoulder shot, camera stays behind Defne on the left. Kerem, on the right, looks at the pencil drawing of his own shop, then raises his eyes to Defne and breaks into a warm, surprised smile. Shallow depth of field, soft rain.
```
