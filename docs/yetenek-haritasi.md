# Yetenek haritası

```mermaid
flowchart LR
    A[Türkçe istek] --> B{İş türü}
    B -->|Hazır senaryo| R[Senaryo tarifi<br/>ürün, sosyal, afiş, yemek…]
    B -->|Serbest sahne| G[Beş katman + kamera dili]
    B -->|Görsel eklendi| X[Görselden prompt]
    B -->|Düzeltme| D[Düzenleme komutu]
    B -->|Video| V[Video prompt'u]
    B -->|Çok çekim| S[Çekim listesi]
    B -->|Teşhis| L[Lint]
    R --> G
    X --> G
    S --> T[Kimlik kartı / referans] --> G
    S --> V
    G --> M[Model profili]
    V --> M
    M --> C[Çekim kartı]
    D --> C
    L --> C
    C --> Q[Kontrol listesi]
```

## Yetenekler

| # | Yetenek | Referans | Komut |
|---|---|---|---|
| **Görsel** ||||
| G1 | Beş katmanlı sahne tarifi; boş katmanı doldurup işaretleme | 01 | `image` |
| G2 | Dört alışkanlık: somut tarif, olumlu tarif, tırnaklı metin, önemli olan başta | 01 | `lint` |
| G3 | Işık, stil, plan, açı, lens, kompozisyon sözlüğü (Türkçe → İngilizce) | 01, 02 | `vocab` |
| G4 | Platform oranı ve metin için boşluklu kompozisyon | 10 | `formats` |
| G5 | Varyasyon (tek eksende 3 kart) ve toplu seri (sabit blok + değişken satır) | SKILL.md | — |
| G6 | Görselden prompt çıkarma | 11 | — |
| **Hazır senaryolar** ||||
| H1 | Ürün (sade fon, yaşam tarzı), sosyal medya, kapak, afiş, infografik | 10 | `new urun`, `new sosyal`, `new kapak`, `new afis` |
| H2 | Yemek, mekân, portre (kendi fotoğrafı), maskot/ikon, illüstrasyon, moodboard | 10 | `new yemek`, `new mekan`, `new portre`, `new maskot`, `new illustrasyon` |
| H3 | Ürün videosu, dikey sosyal video, B-roll, konuşan kişi, kısa film, storyboard | 10 | `new urun-video`, `new sosyal-video`, `new broll`, `new konusan`, `new film` |
| **Tutarlılık** ||||
| T1 | Karakter kimlik kartı ve karakter sayfası | 04 | `card` |
| T2 | Ürün kartı ve ürün referans sayfası; referansla ürün koruma | 04, 10 | `card`, `image` |
| T3 | Kendi fotoğrafıyla kimlik koruma | 10 | `new portre` |
| **Düzenleme** ||||
| D1 | Tek değişiklik + koruma cümlesi; çoklu değişikliği adımlara bölme | 05 | `edit`, `lint --kind edit` |
| D2 | Doğru aracı önerme: konuşarak düzenleme, inpaint, outpaint, upscale | 05 | — |
| **Video** ||||
| V1 | Beş katmanlı video prompt'u; bir çekim, bir aksiyon, bir hareket | 06 | `video` |
| V2 | Kamera hareketleri ve dört kural | 02 | `vocab move` |
| V3 | Metinden / görselden video kararı; başlangıç ve bitiş karesi | 06 | — |
| V4 | Veo ses satırı ve diyalog | 03, 06 | `video --model veo` |
| **Sahne** ||||
| S1 | Çekim listesi + her çekime başlangıç karesi ve video prompt'u | 07 | `film` |
| S2 | Süreklilik raporu: konum (180°), hareket sayısı, ölçek ritmi, ışık | 07 | `film` |
| S3 | İki karakter: isim, yer, iş; iki referans eşleme | 07 | `video`, `lint --chars` |
| **Model** ||||
| M1 | Görsel ve video karar ağacı | 03 | `models` |
| M2 | Modele özel biçim: GPT Image metni, Nano Banana referansı, Midjourney parametreleri, Kling negatif alanı, Seedance etiketleri | 03 | `--model` |
| M3 | Listede olmayan araçlar için genel kurallar | 03 | `--model generic` |
| **Güvence** ||||
| Q1 | Teslim öncesi ve sonuç değerlendirme listeleri | 09 | `lint` |
| Q2 | Gerçek kişi, telif, marka, etiket | 08 | — |
