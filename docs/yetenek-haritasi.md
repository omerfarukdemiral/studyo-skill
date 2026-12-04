# Yetenek haritası

Sunumdaki her işlemin skill'deki karşılığı: hangi yetenek, hangi referans dosyası, hangi komut.

```mermaid
flowchart LR
    A[Türkçe fikir] --> B{Ne isteniyor?}
    B -->|Tek görsel| G1[G1 Sahne tarifi<br/>beş katman]
    B -->|Karakter| T1[T1 Kimlik kartı<br/>+ karakter sayfası]
    B -->|Düzeltme| D1[D1 Düzenleme komutu]
    B -->|Canlandırma| V1[V1 Video prompt'u]
    B -->|Kısa film| S1[S1 Çekim listesi]
    B -->|Teşhis| L1[L1 Lint]
    G1 --> K[K Kamera dili]
    G1 --> M[M Model profili]
    T1 --> G1
    S1 --> T1
    S1 --> F[Başlangıç kareleri] --> V1
    S1 --> S2[S2 İki karakter<br/>180 derece]
    V1 --> M
    M --> C[Çekim kartı]
    D1 --> C
    L1 --> C
    C --> Q[Q Kontrol listesi]
```

## Modül 1 · Görsel

| # | Yetenek | Sunumdaki karşılığı | Referans | Komut |
|---|---|---|---|---|
| G1 | Beş katmanlı sahne tarifi | "Beş katman, beş soru", Prompt Builder demosu | 01 | `image` |
| G2 | Boş katmanı makul seçimle doldurma ve işaretleme | "Yazmadığın her kararı model verir" | SKILL.md | — |
| G3 | Işık sözlüğü (duygu → ifade) | "Işık, sahnenin duygusudur" | 01 | `vocab light` |
| G4 | Stil sözlüğü (malzeme + teknik + doku) | "Aynı sahne, dört farklı malzeme" | 01 | `vocab style` |
| G5 | Sıfatı somut tarife çevirme | Alışkanlık 1 | 01 | `lint` |
| G6 | Yasağı olumlu tarife çevirme | Alışkanlık 2 | 01 | `lint` |
| G7 | Görsel metni tırnak + tipografi, Türkçe harf uyarısı | Alışkanlık 3 | 01, 03 | `image`, `lint` |
| G8 | Önemli olanı başa yazma (özne / kamera önceliği) | Alışkanlık 4, Kopya kâğıdı | 01 | `image --camera-first` |
| G9 | Türkçe anlatımı İngilizce prompt'a çevirme | Bonus: İngilizce yazın | SKILL.md | — |
| G10 | Zayıf prompt teşhisi ve yeniden yazımı | "Aynı fikir, iki prompt" | 01, 09 | `lint` |
| K1 | Çekim ölçeği (6 plan + bedenden tarif) | "Uzaktan yakına altı plan" | 02 | `vocab scale` |
| K2 | Kamera açısı (8 açı, duygu eşlemesi) | Açı şeması, "Aynı an, üç farklı his" | 02 | `vocab angle` |
| K3 | Lens seçimi | "Lens, arka planı büyütür ya da küçültür" | 02 | `vocab lens` |
| K4 | Kompozisyon | "Gözü yönlendiren dört düzen" | 02 | `vocab composition` |
| K5 | Kamera cümlesi kurma, çelişki yakalama | Kopya kâğıdı | 02 | `lint` |
| M1 | Görsel model seçimi | Karar ağacı | 03 | `models` |
| M2 | Modele özel biçim (GPT Image, Nano Banana, Midjourney, Seedream, FLUX) | Model haritası, Demo 2 gözlemleri | 03 | `image --model` |
| T1 | Kimlik kartı yazma | "Kimlik kartı nasıl yazılır?" | 04 | `card` |
| T2 | Karakter sayfası prompt'u | Tutarlılık merdiveni 2 | 04 | `card` |
| T3 | Referanslı sahne + koruma cümlesi | Demo 3 tutarlılık zinciri | 04 | `image` (`references: true`) |
| D1 | Tek değişiklikli düzenleme komutu + koruma cümlesi | "[Ne] → [Neye] + koruma cümlesi" | 05 | `edit` |
| D2 | Çoklu değişikliği adımlara bölme | Demo 4 düzenleme zinciri | 05 | `lint --kind edit` |
| D3 | Doğru düzenleme aracını önerme (inpaint, outpaint, upscale) | Araç kutusu | 05 | — |

## Modül 2 · Video

| # | Yetenek | Sunumdaki karşılığı | Referans | Komut |
|---|---|---|---|---|
| V1 | Beş katmanlı video prompt'u (kamera önce) | "Beş katmanlı video prompt'u" | 06 | `video` |
| V2 | Durumu değil değişimi yazma | "Fotoğraf durumu, video değişimi anlatır" | 06 | — |
| V3 | Bir çekim, bir aksiyon | Kural slaytı | 06 | `lint --kind video` |
| V4 | Küçük hareketleri ekleme | "Küçük hareketleri de yazın" | 06 | `video` (`micro`) |
| V5 | Metinden / görselden video kararı | "İki yol" | 06 | — |
| V6 | Image-to-video'da sadece değişimi yazma | Görselden videoya demosu | 06 | `video` |
| V7 | Başlangıç ve bitiş karesi | İleri teknik | 06 | — |
| V8 | Kamera hareketi (9 hareket) ve dört kural | Hareket demosu, "Dört kural" | 02 | `vocab move`, `lint` |
| V9 | Video model seçimi ve biçimi (Veo ses, Kling negatif, Seedance referans) | Model haritası, karşılaştırma demosu | 03 | `video --model` |
| V10 | Maliyet merdiveni (görsel → taslak → final) | "Ucuzdan pahalıya üç basamak" | 03, 06 | `film` (üretim sırası) |
| S1 | Çekim listesi + başlangıç kareleri + video prompt'ları | "Yağmurda atölyeye" mini filmi | 07 | `film` |
| S2 | Kurgu kontrolü: ölçek ritmi, yön, ışık | "Çekimleri bağlayan üç şey" | 07 | `film` (süreklilik) |
| S3 | İkinci karakter kartı, renk/siluet zıtlığı | "Kerem ile tanışın" | 04 | `card` |
| S4 | İki referansı eşleme | "İki referansı birlikte verin" | 07 | `film` (başlangıç kareleri) |
| S5 | İsim ver, yer ver, iş ver | Muğlak ve net prompt | 07 | `video`, `lint --chars` |
| S6 | 180 derece kuralı denetimi | "180 derece kuralı" | 07 | `film` (süreklilik) |

## Sunumda olmayan, skill'e eklenenler

| # | Yetenek | Neden |
|---|---|---|
| R1 | Sorumlu kullanım: gerçek kişi, telif, marka, etiket | Eleştiride eksik bulunan slayt |
| Q1 | Teslim öncesi ve sonuç değerlendirme listeleri | Uygulama slaytındaki kontrol listesinin genişletilmiş hali |
| A1 | Veo ses satırı (diyalog + ortam sesi) | Modül 3'e köprü |
| P1 | Proje dosyası + Türkçe terim sözlüğü | Katılımcının terim ezberlemesine gerek kalmasın |
