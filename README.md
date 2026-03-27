# Müşteri Segmentasyonu ve Harcama Analizi

Bu çalışma, `Mall_Customers.csv` veri seti kullanılarak bir alışveriş merkezindeki müşterilerin **demografik özellikleri** (yaş, cinsiyet, gelir) ile **harcama davranışları** (Spending Score) arasındaki ilişkiyi incelemek ve müşteri segmentasyonuna yönelik içgörüler üretmek için hazırlanmıştır.

Klasörde oluşturulan Python dosyası: `mall_segmentation_analysis.py`  
Çıktı grafikleri: `figures/` klasörü altında PNG dosyaları olarak saklanır.

---

## Kullanılan Teknolojiler

- **Python**
- **Pandas** – veri okuma, temizleme ve özetleme
- **Matplotlib** – temel grafik çizimi
- **Seaborn** – istatistiksel görselleştirme ve gelişmiş grafikler

---

## Veri Seti Özeti

Veri seti `Mall_Customers.csv` dosyasından okunur ve aşağıdaki temel sütunları içerir:

- **CustomerID**: Müşteri kimliği
- **Gender**: Cinsiyet
- **Age**: Yaş
- **Annual Income (k$)**: Yıllık gelir (bin dolar)
- **Spending Score (1-100)**: Müşterinin harcama/alışveriş davranışını temsil eden skor

Kod içinde ek olarak türetilen değişkenler:

- **age_group**: Yaş grupları (18–24, 25–34, 35–44, 45–54, 55+)
- **income_segment**: Gelir segmentleri (Low, Mid, Upper-mid, High)
- **spending_segment**: Harcama segmentleri (Low, Medium, High)

Bu türetilmiş sütunlar, müşteri segmentasyonunu daha anlaşılır hale getirmek ve görselleştirmeleri zenginleştirmek için kullanılır.

---

## Scripti Çalıştırma

Proje klasöründe aşağıdaki adımları izleyerek scripti çalıştırabilirsiniz:

```bash
cd /Users/evin65/Desktop/PythonCalismalarim/dataAnalyz
source .venv/bin/activate   # sanal ortam kullanıyorsanız
pip install pandas matplotlib seaborn
python mall_segmentation_analysis.py
```

Çalıştırma sonunda tüm grafikler `figures/` klasöründe oluşur ve terminale temel özet tablolar yazdırılır.

---

## Grafikler ve Analiz

### 1. Gelir Segmentine Göre Ortalama Harcama Skoru  
**Dosya:** `figures/income_segment_vs_spending_score.png`

Bu grafikte, müşteriler **yıllık gelir segmentlerine** ayrılmış ve her segment için **ortalama Spending Score** hesaplanmıştır.

- Düşük gelir grubunda harcama skoru genelde daha sınırlıdır.
- Orta ve üst gelir segmentlerinde **ortalama harcama skoru belirgin şekilde yükselir**.
- Bu durum, **yüksek gelirli segmentlerin satış potansiyelinin de daha yüksek olduğunu** gösterir; kampanyalar, premium ürünler ve çapraz satışlar için bu segmentler önceliklendirilebilir.

**İş yorumu:**  
Ürün bazlı satış verisi olmasa da, Spending Score yüksek olan gelir segmentleri “**yüksek değerli müşteri grupları**”nı temsil eder. Satış ekibi ve pazarlama, bu segmentlere yönelik özel teklif ve sadakat programları tasarlayarak geliri artırabilir.

---

### 2. Yaş Grubuna Göre Ortalama Harcama Skoru  
**Dosya:** `figures/age_group_vs_spending_score.png`

Bu grafikte müşteriler yaş gruplarına (18–24, 25–34, 35–44, 45–54, 55+) ayrılmış ve her yaş grubu için ortalama Spending Score hesaplanmıştır.

- Genellikle **25–34 ve 35–44 yaş gruplarında** harcama skorları daha yüksektir.
- Daha ileri yaş gruplarında (örneğin 55+) harcama skorunun nispeten azaldığı gözlenir.

**İş yorumu:**  
Satış artırıcı kampanyalar, özellikle **25–44 yaş aralığındaki müşterilere** odaklandığında daha yüksek dönüşüm ve sepet ortalaması sağlayabilir. Dijital pazarlama, sosyal medya kampanyaları ve özel indirimler bu yaş bandına göre tasarlanmalıdır.

---

### 3. Yıllık Gelir vs Harcama Skoru (Cinsiyete Göre)  
**Dosya:** `figures/income_vs_spending_by_gender.png`

Bu saçılım grafiğinde x ekseninde **yıllık gelir**, y ekseninde **Spending Score** yer alır ve noktalar **cinsiyete göre renklendirilmiştir**.

- Aynı gelir seviyesinde bile Spending Score’un geniş bir aralıkta dağıldığı görülür.
- Bu durum, **sadece gelir bilgisine bakarak müşteri değerini tahmin etmenin yeterli olmadığını**; davranışsal metriklerin (alışveriş sıklığı, ürün tercihleri vb.) de önemli olduğunu gösterir.
- Cinsiyet bazında bakıldığında, veri setine bağlı olarak bazı gelir aralıklarında kadınların/erkeklerin daha yüksek Spending Score’a sahip olduğu bölgeler gözlenebilir.

**İş yorumu:**  
Müşteri segmentasyonu yapılırken yalnızca demografik (yaş, gelir, cinsiyet) değil, **davranışsal (harcama skoru, alışveriş sıklığı, ürün kategorileri)** özellikler de birlikte kullanılmalıdır. Bu grafik, benzer gelir seviyesindeki müşterilerin bile çok farklı değer yaratabildiğini gösterir; bu da kişiselleştirilmiş kampanyaların önemini artırır.

---

### 4. Harcama Segmentlerine Göre Müşteri Dağılımı  
**Dosya:** `figures/spending_segment_distribution.png`

Burada müşteriler Spending Score değerine göre 3 segmente ayrılmıştır:

- **Low**: Düşük harcama eğilimi
- **Medium**: Orta harcama eğilimi
- **High**: Yüksek harcama eğilimi

Grafik, her segmentte kaç müşteri olduğunu gösterir.

- Eğer **High** segmentindeki müşteri sayısı düşük ama Spending Score ortalaması çok yüksekse, bu grup “**az ama çok değerli**” müşteriler olabilir.
- **Medium** segment genellikle en geniş grubu temsil eder ve doğru kampanyalarla High segmente taşınabilecek müşteri potansiyeli barındırır.

**İş yorumu:**  
- **High segmenti** için: Sadakat programları, özel teklifler, VIP avantajlar ile elde tutma (retention) stratejileri geliştirilmelidir.  
- **Medium segmenti** için: Cross-sell/upsell kampanyaları ile harcama seviyesini yükseltmeyi hedefleyen aksiyonlar alınabilir.  
- **Low segmenti** için: Tanıtım kampanyaları, giriş seviye ürünler veya düşük bariyerli teklifler ile müşteriyi aktive etmeye odaklanılabilir.

---

### 5. Yaş Grubu x Harcama Segmenti Isı Haritası  
**Dosya:** `figures/age_group_vs_spending_segment_heatmap.png`

Bu ısı haritası, her **yaş grubu** ve **harcama segmenti** kombinasyonunda kaç müşteri olduğunu gösterir.

- Örneğin, 25–34 yaş grubunda **High** harcama segmentine düşen müşteri sayısı fazlaysa, bu grup hem demografik hem de davranışsal olarak en kritik hedef kitlelerden biridir.
- Bazı yaş gruplarında Low segmentin baskın olması, o yaş aralığındaki müşterilerin henüz yeterince angaje olmadığını gösterebilir.

**İş yorumu:**  
Bu görsel, yaş ve harcama davranışını birlikte ele alarak:

- Hangi yaş gruplarında **yüksek potansiyelli müşterilerin yoğunlaştığını**,
- Hangi yaş gruplarında **müşteri aktivasyonuna veya yeniden kazanıma** odaklanılması gerektiğini

göstermektedir. Satış ve pazarlama ekipleri, kampanyalarını bu matristen çıkan önceliklere göre planlayabilir.

---

## Sonuç ve Önerilen Aksiyonlar

- **Yüksek gelir ve yüksek Spending Score** segmentleri, şirket için en değerli müşterileri temsil eder; bu gruplar için özel teklifler, kişiselleştirilmiş iletişim ve sadakat programları önerilir.
- **25–44 yaş aralığı**, harcama eğilimi en yüksek görünen yaş bandıdır; reklam bütçesi ve kampanya stratejileri bu yaş grubuna ağırlık vererek optimize edilebilir.
- Sadece gelir veya yaş gibi tekil demografik bilgiler yerine, **gelir + yaş + Spending Score** birlikte değerlendirilerek daha doğru müşteri segmentleri oluşturulmalıdır.
- Ürün, şehir veya kategori bazlı gerçek satış verileri sağlandığında; bu segmentasyon modeline entegrasyon yapılarak **“hangi segment hangi ürünü/şehri/kategoriyi daha çok satın alıyor?”** sorusuna da cevap verilebilir ve satış stratejisi daha da rafine edilebilir.

