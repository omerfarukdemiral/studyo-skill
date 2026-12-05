# 02 · Kamera dili

Kamera izleyicinin gözüdür: nereden, ne kadar yakından ve hangi açıdan bakılacağını sen seçersin. Kamera seçimi izleyiciye karakter hakkında ne hissetmesi gerektiğini söyler.

**Kamera cümlesi formülü:** Ölçek + Açı + Lens + Kompozisyon (+ videoda Hareket)

```
Low-angle full shot of Defne on the Camondo Stairs, 24mm wide-angle lens, rule of thirds composition, she stands on the left third against the sky.
```

## Çekim ölçeği: ne kadar yakın?

| Kısa | Türkçe | Prompt | Ne anlatır |
|---|---|---|---|
| EWS | Çok geniş plan | `extreme wide shot` | Mekân başrolde, karakter küçük bir nokta. Açılış, yalnızlık. |
| WS | Geniş plan | `wide shot` | Karakter ve çevresi birlikte; nerede olduğumuzu anlatır. |
| FS | Boy plan | `full shot` | Baştan ayağa: kıyafet, duruş, beden dili. |
| MS | Orta plan | `medium shot` | Belden yukarısı; günlük anlar ve diyalog. |
| CU | Yakın plan | `close-up` | Yüz ve omuzlar; duygu öne çıkar. |
| ECU | Detay plan | `extreme close-up` | Gözler, eller, bir nesne; vurgu ve gerilim. |

Kadrajı **beden üzerinden** de tarif et: `from the waist up`, `head to toe`, `only her eyes fill the frame`. Modeller bu ifadeleri çoğu zaman plan adlarından daha iyi izler.

## Kamera açısı: nereden bakıyoruz?

| Türkçe | Prompt | Etki | Ne zaman |
|---|---|---|---|
| Kuş bakışı | `bird's-eye view, top-down` | Grafik, harita gibi; desen ve düzen | Mekânın şekli, kalabalık, masa üstü |
| Üst açı | `high-angle shot` | Küçük, kırılgan, yalnız | Kaybolmuşluk, yorgunluk |
| Göz hizası | `eye-level shot` | Nötr, samimi, eşit | Varsayılan; tanıtım ve diyalog |
| Alt açı | `low-angle shot` | Güçlü, kahraman | Zafer, kararlılık, otorite |
| Solucan bakışı | `worm's-eye view` | Abartılı, dramatik, mimari | Etkileyici açılışlar |
| Yatık açı | `dutch angle, tilted horizon` | Tedirginlik, dengesizlik | Bir şeylerin ters gittiği an |
| Omuz üstü | `over-the-shoulder shot` | Karakterin baktığını onunla görürüz | Diyalog sahnelerinin temeli |
| Öznel çekim | `POV shot, first-person view` | İzleyici karakterin gözünden bakar | Video, sosyal medya |

Not: Bazı modeller yatık açıyı uygulamaz (denemelerde Nano Banana kadrajı eğmedi, GPT Image eğdi). Açı gelmiyorsa kamera cümlesini başa al ve `the horizon is tilted 20 degrees` gibi somut yaz.

Özel açılar asıl gücünü **sahne dizilerinde** gösterir: önce omuz üstü, sonra yakın plan, sonra öznel çekim.

## Lens: ne kadarını görüyoruz?

| Lens | Prompt | Etki |
|---|---|---|
| 16–24mm geniş açı | `24mm wide-angle lens` / `16mm ultra wide-angle lens` | Çok alan, derinlik abartılı, kenarlar bükülür; arka plan küçük ve uzak |
| 35–50mm normal | `50mm standard lens` | İnsan gözüne en yakın oran; doğal, belgesel |
| 85mm portre | `85mm portrait lens` | Yüz oranları en hoş; arka plan yumuşak |
| 85–200mm telefoto | `200mm telephoto lens, background compression` | Arka plan sıkışır ve büyür: kule sanki karakterin hemen arkasında |

Kısayol: portre için 85mm, mekân için 24mm, "şehir onun arkasında yükseliyor" etkisi için 200mm. Alan derinliği: `shallow depth of field` (arka plan flu) ya da `deep focus` (her şey net).

## Kompozisyon: kadrajın neresinde?

| Düzen | Prompt | Ne yapar |
|---|---|---|
| Üçler kuralı | `rule of thirds composition, subject on the left third, negative space` | Merkezden daha canlı; baktığı yönde boşluk bırak |
| Simetri | `perfectly symmetrical centered composition` | Güçlü, düzenli, biraz teatral; mimariyle iyi çalışır |
| Yönlendiren çizgiler | `leading lines composition, handrails leading the eye to her` | Göz karaktere taşınır |
| Çerçeve içinde çerçeve | `frame within a frame, seen through an arched doorway` | Derinlik ve "gözetleme" hissi |

## Kamera hareketi (video)

| Hareket | Prompt | Etki |
|---|---|---|
| Sabit | `locked-off static camera, no camera movement` | Dikkat tamamen oyuncuda |
| Pan | `slow pan from left to right, staying in one place` | Yerinde yatay dönüş; mekânı keşfetme |
| Tilt | `slow tilt up from the steps to the sky` | Yerinde dikey dönüş; yükseklik ve ölçek |
| Dolly in | `slow dolly in: the camera physically moves toward her face` | Yakınlık, içe dönüş |
| Zoom | `slow zoom in` | Kamera yerinde, lens yaklaşır; daha yapay, keskin vurgu |
| Takip | `tracking shot following her` / `the camera moves backward at her pace` | Yolculuğa ortak oluruz |
| Vinç | `crane shot rising above the stairs, revealing the street` | Bağlamı açar; final ya da açılış |
| Yörünge | `the camera orbits around her in a smooth 90-degree arc, keeping her centered` | Önemli, büyülü an |
| El kamerası | `handheld camera, natural documentary shake` | Gerçeklik, aciliyet, gerilim |

Dolly ile zoom'u karıştırma: dolly'de kamera gider, zoom'da lens yaklaşır.

### Kamera cümlesinin dört kuralı (video)

1. **Tek hareket seç.** "Pan and zoom and orbit" yazarsan model birini seçer ya da sallantılı bir karışım üretir.
2. **Hızı ve yönü söyle:** `slow, smooth, left to right, from ground level up`.
3. **Durağanlığı da iste:** Kamera dursun istiyorsan açıkça yaz: `locked-off static camera, no camera movement`.
4. **Hareketi duyguyla eşle:** Dolly in yakınlık kurar, vinç bağlam açar, orbit vurgular, el kamerası gerçeklik katar.

## Kopya kâğıdı

| Türkçe | Prompt |
|---|---|
| Çok geniş / geniş plan | `extreme wide shot / wide shot` |
| Boy / orta plan | `full shot / medium shot` |
| Yakın / detay plan | `close-up / extreme close-up` |
| Kuş bakışı / üst açı | `bird's-eye view / high-angle shot` |
| Göz hizası / alt açı | `eye-level / low-angle shot` |
| Solucan bakışı / yatık açı | `worm's-eye view / dutch angle` |
| Omuz üstü / öznel çekim | `over-the-shoulder / POV shot` |
| Geniş açı / telefoto | `24mm wide-angle / 200mm telephoto` |

Çelişen ifade kullanma: `extreme close-up` ile `full body` aynı karede olmaz.
