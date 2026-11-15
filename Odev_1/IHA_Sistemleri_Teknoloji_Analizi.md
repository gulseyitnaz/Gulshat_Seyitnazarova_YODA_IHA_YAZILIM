# İHA Sistemleri ve Teknoloji Analizi

**Ödev 1.1 & 1.2 · Savaşan İHA takımlarının incelenmesi ve temel sistem bileşenleri**

> **Hazırlayan:** Gulshat Seyitnazarova  
> **Öğrenci No:** 26058908  
> **İncelenen takımlar:** TUNGA SAYE · ELFATEK RACLAB · RACLAB GRIFFIN (2022)

---

## 📋 İçindekiler

1. [Ödev 1.1 — 2022 Savaşan İHA Takımlarının Analizi](#ödev-11--2022-savaşan-i̇ha-takımlarının-analizi)
   - [Takımların genel karşılaştırması](#takımların-genel-karşılaştırması)
   - [TUNGA SAYE](#1-tunga-saye)
   - [ELFATEK RACLAB](#2-elfatek-raclab)
   - [RACLAB GRIFFIN](#3-raclab-griffin)
   - [Ortak bulgular](#ortak-bulgular-ve-değerlendirme)
2. [Ödev 1.2 — İHA Sistem Bileşenleri](#ödev-12--i̇ha-sistem-bileşenleri)
   - [Yer kontrol istasyonu](#yer-kontrol-istasyonu)
   - [Pixhawk uçuş kontrol kartları](#pixhawk-uçuş-kontrol-kartları)
   - [ArduPilot ve PX4](#ardupilot-ve-px4-otopilot-yazılımları)
   - [Görev bilgisayarı](#görev-bilgisayarı)
   - [MAVLink](#mavlink-haberleşme-protokolü)

> [!NOTE]
> Bu belge, verilen PDF'deki bilgiler yeniden düzenlenerek hazırlanmıştır. Metindeki belirgin karakter ve yazım bozulmaları düzeltilmiş; teknik iddialar bağımsız olarak doğrulanmamıştır. Özellikle donanım karşılaştırma tabloları, **orijinal ödevde belirtilen değerleri** yansıtır.

---

# Ödev 1.1 — 2022 Savaşan İHA Takımlarının Analizi

## Takımların genel karşılaştırması

| Bileşen / özellik | TUNGA SAYE | ELFATEK RACLAB | RACLAB GRIFFIN |
|:--|:--|:--|:--|
| **Uçuş kontrol kartı** | Pixhawk 2 Cube | Pixhawk Cube Orange | Pixhawk Cube Orange |
| **GPS** | Belirtilmemiş | Here 3 | Here 3 |
| **Otopilot** | ArduPilot | ArduPilot | ArduPilot (referanslarda geçiyor) |
| **Yer istasyonu / arayüz** | Mission Planner | QGroundControl, FlightGear, özel arayüz | Özel yer istasyonu yazılımı |
| **Görev bilgisayarı** | Jetson Xavier NX; Raspberry Pi 4 haberleşme köprüsü | Jetson Xavier NX | NVIDIA Jetson Nano |
| **Nesne tespiti** | YOLOv5x | SSD MobileNet-V2 planı; YOLOv5 modelleri incelenmiş | Tiny YOLOv3 |
| **Nesne takibi** | Takımın kendi algoritması | Re3 + optik akış + iki PID | Re3 + görüş dışı takip + PID |

> [!IMPORTANT]
> **Genel eğilim:** Üç takım da Pixhawk/Cube ailesinden bir uçuş kontrol kartı seçmiştir. Takip için iki takım **Re3**, bir takım ise **kendi geliştirdiği algoritmayı** kullanmıştır. Nesne tespitinde YOLO modelleri önemli yer tutsa da ELFATEK RACLAB için nihai model seçimi kaynak metinde kesinleştirilmemiştir.

## 1. TUNGA SAYE

**Kategori:** Savaşan İHA · **Yıl:** 2022

### 1.1 Uçuş kontrol kartı — Pixhawk 2 Cube

**Seçilme nedenleri:**

- Görüntü işleme bilgisayarı ile uçuş kontrol kartı arasındaki haberleşmede köprü olarak kullanılan **Raspberry Pi 4** ile uyumlu olması.
- Takımın ihtiyaçlarına göre yeterli/yüksek işlem gücü sunması.
- **Üçlü sensör** yapısıyla dış etkenlerin etkisini azaltması.
- Geliştirmeye açık **ArduPilot** otopilot yazılımını desteklemesi.

### 1.2 Otopilot ve yer istasyonu

| Bileşen | Tercih | Gerekçe |
|:--|:--|:--|
| Otopilot | **ArduPilot** | Açık kaynaklı; geliştirmeye elverişli |
| Yer kontrol istasyonu | **Mission Planner** | Açık kaynaklı, Pixhawk ile uyumlu; takımın deneyimi var |

### 1.3 Nesne tespiti — YOLOv5x

**Kullanılan teknoloji:** NVIDIA Jetson Xavier NX · OpenCV · C++ · **YOLOv5x**

Takım, önceki yarışmalardan elde edilen performans verilerini ve **SSD, Faster R-CNN, YOLO** karşılaştırmalarını değerlendirerek YOLO ailesiyle devam etmiştir. YOLOv5, YOLOv5m, YOLOv5l ve YOLOv5x sürümlerinin karşılaştırılması sonucunda **YOLOv5x** seçilmiştir.

**Kararın gerekçeleri:**

- Kaynakta daha yüksek olduğu belirtilen **FPS** ve doğruluk ölçütleri: **precision (hassasiyet), recall (geri çağırma), F1 ve mAP**.
- Daha yüksek gecikme süresinin, performans kazanımı için kabul edilmesi.
- **128 GB** depolamanın yeterli görülmesi.
- Hız avantajı nedeniyle **C++** tercih edilmesi.

### 1.4 Nesne takibi — Özgün algoritma

Takım, **KCF, GOTURN, CSRT, MOSSE ve SiamMask-E** algoritmalarını incelemiş; yarışma ihtiyaçları için yetersiz bularak kendi takip yöntemini geliştirmiştir.

**Takip akışı:**

```mermaid
flowchart TD
    A["Kamera görüntüsü"] --> B["YOLOv5x ile hedef İHA tespiti"]
    B --> C["Hedefin merkez koordinatını belirleme"]
    C --> D["Önceki iki merkez + güncel merkez"]
    D --> E["Bir sonraki hedef konumunu tahmin etme"]
    E --> F["Yunuslama / yuvarlanma / yalpalanma komutları"]
    F --> G["Uçuş kontrol kartı"]
    C --> H{"Hedef kayboldu mu?"}
    H -->|Evet| I["3 saniye sonra takibi bitir"]
    H -->|Hayır| D
```

**Takip koşulları:**

- Algoritma, geçmiş **iki merkez noktası** ile mevcut konum arasındaki farktan yararlanarak sonraki konumu tahmin eder.
- Hedefe göre merkez farkını azaltacak uçuş komutları gönderilir.
- Hedef kaybolduktan **3 saniye** sonra takip sonlandırılır.
- Hedef, görüntü kadrajının yaklaşık **%8–10'u** düzeyinde tutulur (kaynak ifadesi).

---

## 2. ELFATEK RACLAB

**Kategori:** Savaşan İHA · **Yıl:** 2022

### 2.1 Uçuş kontrol kartı — Pixhawk Cube Orange + Here 3 GPS

**Seçilme nedenleri:**

- İşlem hızı ve sensör kalitesi.
- Kullanım kolaylığı ve ek donanımın kalitesi.
- **ArduPilot** uyumluluğu.
- Donanımın elde bulunması ve takımın bu sistemde deneyimli olması.
- **Here 3 GPS:** Daha yeni, yüksek hassasiyetli ve Cube ile uyumlu bir seçenek olarak değerlendirilmesi.

### 2.2 Otopilot, simülasyon ve yer istasyonu

| Amaç | Kullanılan araç |
|:--|:--|
| Otopilot | **ArduPilot** |
| Harita üzerinde rota ve uçuş izleme | **QGroundControl** |
| Üç boyutlu uçuş simülasyonu | **FlightGear** |
| Cihazlar arası mesajlaşma | **MAVLink** |
| Uçuş kayıtlarını analiz etme | **MAVLink Log Graph** |
| Çoklu kullanıcı izleme | **Takımın kendi arayüzü** |

Bu sistemler simülasyonda birbirine bağlanmıştır. Hazır arayüzler yeterli görülmediği ve aynı anda birden fazla kişinin uçuşu izlemesi gerektiği için takım **kendi arayüzünü** geliştirmiştir.

### 2.3 Nesne tespiti — SSD MobileNet-V2 planı

**Görev bilgisayarı:** NVIDIA Jetson Xavier NX

Takım, **YOLOv5 sürümlerini** karşılaştırmış; yüksek çözünürlük gerektiren durumlarda **YOLOv5** ve **YOLOv5l** modellerinden iyi sonuç aldığını belirtmiştir. Buna rağmen ana plan, **SSD MobileNet-V2 ile kendi modelini eğitmektir**.

**Öncelikli ölçütler:**

- **10 FPS'in üzerinde** çalışma hedefi.
- Yüksek çözünürlük.
- Kalabalık olmayan ortamda yeterli doğruluk.

> [!WARNING]
> Kaynak metne göre **kullanılacak nihai tespit modeli kesin değildir**. SSD MobileNet-V2 planı ile YOLO karşılaştırmasının sonuçları birbirinden ayrı değerlendirilmelidir.

### 2.4 Nesne takibi — Re3 + optik akış + PID

- **Re3:** Ana takip algoritması.
- **Optik akış:** Hedef görüş dışına çıktığında takibi desteklemek için düşünülmüş.
- **İki ayrı PID:** Yönelme kontrolü için kullanılmış.
- **Seçilme gerekçesi:** Literatür taramasında FPS ve doğruluk karşılaştırmalarının uygun bulunması.

---

## 3. RACLAB GRIFFIN

**Kategori:** Savaşan İHA · **Yıl:** 2022

### 3.1 Uçuş kontrol kartı — Pixhawk Cube Orange + Here 3 GPS

**Seçilme nedenleri:**

- Jetson'dan gelen komutları işleyebilmesi.
- **MAVLink** desteği.
- Farklı modüllerle kolay kullanılabilmesi.
- Sensör izolasyonu sayesinde daha kararlı ölçüm sunması.

### 3.2 Otopilot ve yer istasyonu

Takımın yer istasyonu **kendi geliştirdiği yazılım** üzerine kuruludur. **Windows** bilgisayar, yazılımın desteklenmesi ve yaygın kullanımı nedeniyle tercih edilmiştir.

> [!NOTE]
> **ArduPilot**, incelenen takımın kaynaklarında referanslar bölümünde geçmektedir. Ancak asıl metinde doğrudan açıklanmadığı ve tercih gerekçesi verilmediği için bu seçim **kaynakta kesin olarak belgelenmemiştir**.

### 3.3 Nesne tespiti — Tiny YOLOv3

**Görev bilgisayarı:** NVIDIA Jetson Nano

Jetson Nano üzerinde **dokuz model** test edilmiştir. Yüksek çözünürlük ve FPS karşılaştırmasında **SSD MobileNet-V2** ile **Tiny YOLOv3** ön plana çıkmış; takım **Tiny YOLOv3** kullanmaya karar vermiştir.

**Tercih nedeni:** Görüntüyü tek geçişte işleyebilmesi ve gerçek zamanlı çalışmaya uygunluğu.

### 3.4 Nesne takibi — Re3 + görüş dışı takip + PID

- Ana takip algoritması: **Re3**.
- İlave işlev: **Görüş dışı takip**.
- Kontrol yaklaşımı: **PID**.
- **Seçilme gerekçesi:** Literatür taramasının sonuçları.

---

## Ortak bulgular ve değerlendirme

| İncelenen alan | Gözlem |
|:--|:--|
| **Uçuş kontrolü** | Üç takım da Cube ailesinden bir kart seçmiştir. |
| **Otopilot** | ArduPilot ortak teknoloji olarak anılmaktadır; GRIFFIN için kaynakta doğrudan açıklama sınırlıdır. |
| **Nesne tespiti** | YOLO ailesi üç takımın değerlendirmelerinde yer alır; ELFATEK'in nihai model seçimi belirsizdir. |
| **Nesne takibi** | ELFATEK ve GRIFFIN **Re3**; TUNGA **özgün algoritma** kullanmıştır. |
| **Eksik karşılaştırma** | Kaynakta üç takım için **ArduPilot ile PX4 arasında açık bir karşılaştırma** bulunmadığı belirtilmektedir. |

**Sonuç:** İncelenen tasarımlarda gerçek zamanlı nesne tespiti, kararlı uçuş kontrolü ve hedefin takibi temel önceliklerdir. Donanım ve algoritma seçimleri; ekip deneyimi, işlem kapasitesi, uyumluluk, FPS ve doğruluk gibi gerekçelere dayandırılmıştır.

---

# Ödev 1.2 — İHA Sistem Bileşenleri

## Sistemin genel mimarisi

Uçuş kontrol kartı, görev bilgisayarı ve yer kontrol istasyonu farklı görevler üstlenir. Kaynakta açıklanan tipik iletişim yapısı şöyledir:

```mermaid
flowchart LR
    A["📷 Kamera"] --> B["🧠 Görev bilgisayarı<br/>Jetson / Raspberry Pi<br/>Görüntü işleme ve karar"]
    B <-->|"UART üzerinden MAVLink"| C["✈️ Uçuş kontrol kartı<br/>Pixhawk + ArduPilot / PX4<br/>Uçuş ve denge kontrolü"]
    C <-->|"Telemetri üzerinden MAVLink"| D["🖥️ Yer kontrol istasyonu<br/>Uçuş izleme, komut, kayıt"]
    C --> E["Uçuş kumandaları / yüzeyleri"]
```

| Bileşen | Temel sorumluluk |
|:--|:--|
| **Yer kontrol istasyonu** | Uçuşu izler, görev ve komut verir, kayıt tutar. |
| **Uçuş kontrol kartı** | Sensör verilerini işler, uçuş durumunu hesaplar, uçuşu dengeler ve kontrol eder. |
| **Görev bilgisayarı** | Kamera verisini işler, hedefi tespit/takip eder ve uçuş kartına uygun komut gönderir. |
| **MAVLink** | Cihazlar arasında mesaj alışverişini sağlayan haberleşme protokolüdür. |

## Yer kontrol istasyonu

**Tanım:** İHA ile kablosuz bağlantı (telemetri radyosu, Wi-Fi veya başka bir bağlantı) üzerinden haberleşerek uçuşun yerden izlenmesini ve yönetilmesini sağlayan sistemdir.

**Üç temel görevi:** **İzleme · Komut verme · Kayıt tutma**

| Yazılım | Kaynakta belirtilen kullanım |
|:--|:--|
| **Mission Planner** | ArduPilot ile kullanım için önerilen yer istasyonu. |
| **QGroundControl** | PX4 için önerilen ve rota/uçuş izlemeyi destekleyen yazılım. |
| **Özel geliştirilmiş arayüzler** | Takımın özel ihtiyaçları ve çoklu izleme gereksinimleri için kullanılabilir. |

**Uyumluluk notu:** Kaynakta, ArduPilot ve PX4'ün MAVLink kullandığı için bazı ortak haberleşme senaryolarının mümkün olduğuna değinilir. Bu, bütün yazılımların tüm işlevlerde birebir eşdeğer olduğu anlamına gelmez.

## Pixhawk uçuş kontrol kartları

Pixhawk, İHA'nın uçuşunu kontrol eden **donanımdır**. Sensörlerden gelen verileri işler, uçuş durumunu hesaplar ve kontrol yüzeylerine gönderilecek komutların belirlenmesini sağlar.

### İşlemci karşılaştırması

| Model | İşlemci hızı | Donanım nesli | Kaynakta belirtilen avantajı | Mimari |
|:--|--:|:--|:--|:--|
| **Pixhawk 2.4.8** | 168 MHz | Eski | Düşük maliyet | Cortex-M4 |
| **Pixhawk 6C** | 480 MHz | Yeni | Fiyat/performans | Cortex-M7 |
| **Pixhawk 6X** | 480 MHz | Yeni | Gelişmiş donanım | Cortex-M7 |
| **Cube Orange** | 400 MHz | Yeni | Modüler tasarım | Cortex-M7 |
| **Pixhawk 2 Cube** | 168 MHz | Eski | Modüler tasarım | Cortex-M4 |

### Sensör karşılaştırması

| Model | IMU sayısı | Barometre | Dahili pusula | Sensör yedekliliği |
|:--|:--|:--:|:--|:--|
| **Pixhawk 2.4.8** | Birden fazla sensör; eski mimari | 1 | Var | Sınırlı |
| **Pixhawk 6C** | 2 | 1 | Var | Çok iyi |
| **Pixhawk 6X** | 3 | 2 | Var | Çok iyi |
| **Cube Orange** | 3 | 2 | Var | Çok iyi |
| **Pixhawk 2 Cube** | 3 | 2 | Revizyona bağlı | İyi |

### Port karşılaştırması

| Model | PWM çıkışı | UART | I²C | CAN |
|:--|:--|:--|:--|:--:|
| **Pixhawk 2.4.8** | 8 MAIN + 6 AUX | 5 | 2 | 2 |
| **Pixhawk 6C** | 16 | 3 genel amaçlı | 1 | 2 |
| **Pixhawk 6X** | 16 | 4 genel amaçlı | 1 | 2 |
| **Cube Orange** | 14 | 5 | Taşıyıcıya bağlı | 2 |
| **Pixhawk 2 Cube** | 14 | 5 | Taşıyıcıya bağlı | 2 |

> [!NOTE]
> Orijinal belgede port tablosunun başlığı **“PMW çıkışı”** olarak yazılmıştır; burada teknik terim **PWM çıkışı** olarak düzeltilmiştir. Donanım sayıları ve özellikler ise kaynakta yer aldığı şekliyle aktarılmıştır.

### Modellerin avantajları ve sınırlamaları

| Model | Kaynakta verilen konumlandırma | Öne çıkan noktalar |
|:--|:--|:--|
| **Pixhawk 2.4.8** | En düşük maliyet | Eski model; daha sınırlı işlemci kapasitesi, donanım ve sensör yedekliliği. |
| **Pixhawk 6C** | Orta/üst fiyat | 480 MHz işlemci, yedekli IMU, güncel tasarım, üretici desteği, modern bağlantılar, titreşim izolasyonu. |
| **Pixhawk 6X** | Üst seviye | Güçlü işlemci, gelişmiş sensör yedekliliği, Ethernet gibi ek bağlantılar, kapsamlı sistem entegrasyonu. |
| **Cube Orange** | Yüksek fiyat | Çoklu IMU, çift barometre, değiştirilebilir modül, taşıyıcı kart ve profesyonel ürün ekosistemi. |
| **Pixhawk 2 Cube / Cube Black** | Eski / EOL olarak değerlendirilmiş | Çevrim içi fiyat bilgisine ulaşmak zor; bazı satıcılarda hâlâ bulunabildiği belirtilmiş. |

**Kaynakta varılan satın alma değerlendirmesi:** TUNGA'nın kullandığı **Pixhawk 2 Cube** modelinin eski adının **Pixhawk 2.1 / Cube Black** olduğu, ürünün **EOL (üretim/ömür sonu)** olarak işaretlendiği ve bu nedenle güncel fiyat bilgisine ulaşmanın zorlaştığı ifade edilmektedir. Metinde, Cube Black yerine daha gelişmiş **Cube Orange** seçiminin daha uygun olabileceği görüşü yer almaktadır.

## ArduPilot ve PX4 otopilot yazılımları

Otopilot yazılımı, uçuş kontrol kartına yüklenir. Sensörlerden veri okur, uçuş modlarını yönetir ve örneğin sinyal kaybında **eve dönüş** gibi güvenlik davranışlarını uygulayabilir.

| Başlık | ArduPilot | PX4 |
|:--|:--|:--|
| **Lisans yaklaşımı** | Açık kaynaklı | Açık kaynaklı |
| **Kaynakta vurgulanan yönü** | Çok sayıda hazır uçuş modu ve görev özelliği | ROS 2 ve geliştirici odaklı entegrasyonlar |
| **Kaynakta önerilen yer istasyonu** | Mission Planner | QGroundControl |
| **Mesajlaşma protokolü** | MAVLink | MAVLink |

**Değerlendirme:** Her iki sistem de açık kaynaklıdır. Seçim; yapılacak görev, hazır uçuş fonksiyonlarının gerekliliği ve yazılım entegrasyonu ihtiyaçlarına göre yapılmalıdır.

## Görev bilgisayarı

**Tanım:** Uçuş kontrol kartının yanında çalışan; görüntü işleme, yapay zekâ ile nesne tanıma ve karmaşık hesaplamaları gerçekleştiren küçük bilgisayardır.

### Kaynakta belirtilen örnekler

- **NVIDIA Jetson Orin Nano Super**
- **NVIDIA Jetson Orin NX**
- **Raspberry Pi 5**
- **NVIDIA Jetson AGX Orin**

### Seçim kriterleri

| Kriter | Neden önemli? |
|:--|:--|
| **İşlem kapasitesi** | Görüntü analizi ve yapay zekâ hesaplamaları |
| **Ağırlık** | İHA üzerindeki yük |
| **Soğutma** | Çalışma sırasında ısının yönetimi |
| **Bağlantılar** | Uçuş kontrol kartı ve diğer cihazlarla haberleşme |
| **Yazılım desteği** | Kullanılacak kütüphane ve algoritmaların çalıştırılması |
| **Enerji tüketimi** | Uçuş sisteminin güç bütçesi |

### Görev paylaşımı

```mermaid
flowchart TD
    A["Kameradan görüntü al"] --> B["YOLO ile hedefi tespit et"]
    B --> C["Takip algoritmasıyla hedefi izle"]
    C --> D["Gerekli hareketi hesapla"]
    D --> E["MAVLink komutu oluştur"]
    E --> F["Pixhawk'a ilet"]
    F --> G["Uçuş kontrol kartı uçuşu yönetir"]
```

**Temel ayrım:** **Pixhawk** uçuşun kontrolünden ve dengeden sorumluyken, **Jetson/görev bilgisayarı** kamera görüntüsünü işler, hedefi bulur ve takip sonucuna göre uçuş kartına komut gönderir.

## MAVLink haberleşme protokolü

**MAVLink**, görev bilgisayarı, uçuş kontrol kartı ve yer istasyonu arasında mesajlaşmayı sağlayan ortak haberleşme protokolüdür.

### Haberleşme kanalları

| Bağlantı | Kaynakta verilen örnek |
|:--|:--|
| **Görev bilgisayarı ↔ uçuş kontrol kartı** | UART kablosu üzerinden MAVLink |
| **Uçuş kontrol kartı ↔ yer kontrol istasyonu** | Telemetri radyosu üzerinden MAVLink |

### MAVLink 1 ve MAVLink 2

| Özellik | MAVLink 1 | MAVLink 2 |
|:--|:--|:--|
| **Sürüm** | İlk sürüm | Geliştirilmiş sürüm |
| **Mesaj çeşitliliği** | Daha sınırlı | Daha fazla mesaj türü |
| **Verimlilik** | Temel protokol | Kaynağa göre daha az gereksiz veri |
| **Güvenlik imzası** | Kaynakta belirtilmemiş | Destekler |
| **Geriye dönük uyumluluk** | — | Eski cihazlarla uyumlu çalışabilme |

### Merkezde uçuş kontrol kartı

Uçuş kontrol kartı sistemin iletişim merkezinde bulunur:

1. **Yer kontrol istasyonu** uçuşu izler, görev gönderir ve uçuş modunu değiştirir.
2. **Görev bilgisayarı** görüntüye göre hedefle ilgili karar verir, bunu uçuş kartının anlayacağı komutlara dönüştürür.
3. **Uçuş kontrol kartı** iki taraftan gelen komutları ve sensör verilerini işleyerek uçuşu yönetir; durum bilgilerini geri gönderir.

---

## Sonuç ve genel bakış

> **Uçuş kontrol kartı** İHA'nın güvenli ve dengeli şekilde uçmasını sağlar.  
> **Görev bilgisayarı** görüntü işleme, hedef tespiti ve takip işini yürütür.  
> **Yer kontrol istasyonu** sistemi yerden yönetir ve izler.  
> **MAVLink** bu bileşenler arasında haberleşme kurulmasına yardımcı olur.

Bu ayrım, analiz edilen takımların neden farklı işlemci ve takip algoritmaları kullansalar da benzer bir **uçuş kontrolü + görev bilgisayarı + yer istasyonu** mimarisinde buluştuklarını anlamayı kolaylaştırır.

---

<sub>**Kaynak:** “26058908_Gulshat_Seyitnazarova (1).pdf”, 5 sayfa. Bu çalışma PDF'nin Markdown biçiminde yeniden düzenlenmiş sürümüdür; harici araştırma veya bağımsız teknik doğrulama içermez.</sub>
