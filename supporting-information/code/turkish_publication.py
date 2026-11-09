"""Turkish labels for the same computed tables and figure objects."""
from pathlib import Path
import re
from matplotlib.text import Text

BASE = Path(__file__).resolve().parents[1]
PAIRS = r'''Net increase in existing-asset annual volume (%)|||Mevcut varlık yıllık hacminde net artış (%)
Net transaction fee (basis points)|||Net işlem ücreti (baz puan)
Change in annual operating profit: illustrative venue|||Yıllık faaliyet kârı değişimi: örnek platform
USD million relative to baseline|||Başlangıca göre milyon USD
Central scenario|||Merkez senaryo
PHYSICAL RESOURCE|||FİZİKSEL KAYNAK
Home / stored oil\nRoad / compute capacity|||Konut / depolanmış petrol\nYol / hesaplama kapasitesi
ENFORCEABLE CLAIM|||GEÇERLİ HAK
Ownership / rental income\nDelivery / timed use|||Mülkiyet / kira geliri\nTeslim / süreli kullanım
TOKEN RECORD|||TOKEN KAYDI
Holder and quantity\nLocation and maturity\nPerformance conditions|||Hak sahibi ve miktar\nKonum ve vade\nİfa koşulları
PERFORMANCE CHECK|||İFA KONTROLÜ
Custody and title\nMetering and capacity|||Saklama ve mülkiyet\nÖlçüm ve kapasite
SETTLEMENT|||TAKAS
Eligibility and payment\nReconcile obligations|||Uygunluk ve ödeme\nYükümlülük mutabakatı
DELIVERY|||TESLİM
Service or asset delivered\nClaim exercised / retired|||Hizmet veya varlık teslimi\nHakkın kullanımı / itfası
Economic test: additional useful surplus versus a conventional digital system|||İktisadi sınama: geleneksel dijital sisteme göre ek yararlı fazla
A transferable record does not create housing, oil or physical capacity.|||Devredilebilir kayıt konut, petrol veya fiziksel kapasite yaratmaz.
1. DEFINE SERVICE|||1. HİZMETİ TANIMLA
Quality, latency, availability\nReference energy ceiling|||Kalite, gecikme, erişim\nReferans enerji tavanı
2. METER + AUDIT|||2. ÖLÇ VE DENETLE
Successful workload\ne = 0.00031 kWh / workload|||Başarılı iş yükü\ne = 0.00031 kWh / iş yükü
3. CALCULATE BILL|||3. FATURAYI HESAPLA
E0 = 1 kWh; c = $0.10/kWh\n1 + markup = 20|||E0 = 1 kWh; c = $0.10/kWh\n1 + ek maliyet = 20
BASELINE|||BAŞLANGIÇ
Debit J = 0.00031 EACT\nPrice P = $2/EACT\nBill J × P = $0.000620|||Kullanım J = 0.00031 EACT\nFiyat P = $2/EACT\nFatura J × P = $0.000620
30% LOWER MEASURED ENERGY|||ÖLÇÜLEN ENERJİ %30 AZALIYOR
Debit J = 0.000217 EACT\nSame index and multiplier\nBill J × P = $0.000434|||Kullanım J = 0.000217 EACT\nAynı endeks ve çarpan\nFatura J × P = $0.000434
Pass-through requires unchanged quality, an updated meter and no offsetting markup.|||Aktarım için kalite sabit kalmalı, ölçüm güncellenmeli, marj tasarrufu silmemelidir.
Illustrative contract. If energy is only 5% of full cost, a 30% energy saving cuts full cost by 1.5%.|||Örnek sözleşme: enerjinin maliyet payı %5 ise %30 enerji tasarrufu tam maliyeti %1.5 azaltır.
Observed 2023 world imports|||Gözlenen 2023 dünya ithalatı
Released capital stock|||Serbest kalan sermaye stoku
Annual financing equivalent|||Yıllık finansman eşdeğeri
Token-specific annual share|||Tokena özgü yıllık pay
All process improvement|||Tüm süreç iyileştirmesi
Assumed token-specific share|||Varsayılan tokena özgü pay
USD million per year|||Yıllık milyon USD
Country financing equivalents|||Ülke finansman eşdeğerleri
Assumptions: 25% coverage × 2 days saved × 8% annual rate; 25% incremental share|||Varsayımlar: %25 kapsam × 2 gün × %8 yıllık oran; %25 ek katkı
Energy|||Enerji
Logistics|||Lojistik
Manufact.|||İmalat
Manufacturing|||İmalat
Purchasing sector|||Alıcı sektör
Supplying sector|||Tedarikçi sektör
Assumed input coefficients A|||Varsayılan girdi katsayıları A
Direct cost reduction|||Doğrudan maliyet azalışı
With input propagation|||Girdi yayılımıyla birlikte
Reduction (%)|||Azalış (%)
Price response at full pass-through|||Tam geçişkenlikte fiyat tepkisi
$\Delta p=(I-A^{T})^{-1}\Delta v$   |   Illustrative network, not estimated country multipliers|||$\Delta p=(I-A^{T})^{-1}\Delta v$   |   Örnek ağ; tahmin edilmiş ülke çarpanı değildir
NET DISTRIBUTABLE SURPLUS|||NET DAĞITILABİLİR FAZLA
Separate exercise: $1 billion per year|||Ayrı hesap: yılda 1 milyar dolar
WAGES|||ÜCRETLER
Worker compensation|||Emek ödemeleri
PRICES|||FİYATLAR
Purchasing-power gain|||Satın alma gücü
OWNERSHIP|||MÜLKİYET
Net capital income|||Net sermaye geliri
TRANSFERS|||TRANSFERLER
Tax-financed receipts|||Vergiyle finansman
Broad diffusion|||Geniş yayılım
Concentrated|||Yoğunlaşmış
Lowest 20%|||En alt %20
Highest 20%|||En üst %20
Q2|||D2
Q3|||D3
Q4|||D4
USD per household per year|||Hane başına yıllık USD
Distribution depends on channel shares and ownership; transition losses are additional|||Dağılım kanal paylarına ve mülkiyete bağlıdır; geçiş kayıpları ayrıca düşülür.'''
FIGURE_LABELS = dict(line.replace(r'\n','\n').split('|||') for line in PAIRS.splitlines())

def localize_figure(fig):
    fig.canvas.draw()
    for ax in fig.axes:
        for axis in ['x','y']:
            labels = [item.get_text() for item in getattr(ax,f'get_{axis}ticklabels')()]
            if any(label in FIGURE_LABELS for label in labels):
                getattr(ax,f'set_{axis}ticks')(getattr(ax,f'get_{axis}ticks')(),
                    labels=[FIGURE_LABELS.get(label,label) for label in labels])
    for item in fig.findobj(Text):
        label = item.get_text()
        if label in FIGURE_LABELS:
            item.set_text(FIGURE_LABELS[label])
        elif re.fullmatch(r'\$[\d.]+ (trillion|billion)', label):
            item.set_text(label.replace('trillion','trilyon').replace('billion','milyar'))

TABLE_PAIRS = r'''Calculated venue outcomes; USD million except volume (USD trillion).|||Hesaplanan platform sonuçları; hacim (trilyon USD) dışında milyon USD.
Task-cost scenarios; inputs and gains in percent. Annualized gains assume a ten-year transition.|||Görev maliyeti senaryoları; girdiler ve kazanımlar yüzde olarak verilmiştir. Yıllıklaştırma on yıllık geçiş varsayar.
AI service response to a 30 percent price cut. All outcomes are ratios to baseline.|||Yapay zekâ hizmetinin yüzde 30 fiyat azalışına tepkisi. Tüm sonuçlar başlangıca oranlardır.
Annual purchasing-power-equivalent gain per household (USD), with relative gains in percent. Quintiles have equal populations; all inputs are hypothetical.|||Hane başına yıllık satın alma gücü eşdeğeri kazanç (USD) ve yüzde olarak göreli kazanımlar. Dilim nüfusları eşittir; tüm girdiler varsayımsaldır.
AI service surplus changes (USD thousand per year). Capacity rationing allocates service to the highest willingness to pay; external costs are excluded.|||Yapay zekâ hizmeti fazlasındaki değişimler (yıllık bin USD). Kapasite kısıtında hizmet en yüksek ödeme isteğine tahsis edilir; dışsal maliyetler dışlanır.
Official 2023 baselines: GDP and merchandise imports in USD billion, import/GDP ratio in percent. World is an independent aggregate, not the sum of the selected countries. Source: World Bank WDI.|||Resmî 2023 tabanları: GSYH ve mal ithalatı milyar USD, ithalat/GSYH oranı yüzde. Dünya, seçilen ülkelerin toplamı değil bağımsız toplamdır. Kaynak: Dünya Bankası WDI.
Conditional inventory-financing equivalents (USD million): 25 percent coverage, two days saved, annual financing rate 8 percent; token-specific column assumes only one quarter is additional to ordinary digitalization. Before implementation costs.|||Koşullu stok finansmanı eşdeğerleri (milyon USD): yüzde 25 kapsam, iki gün tasarruf, yüzde 8 yıllık finansman oranı. Tokena özgü sütun yalnız dörtte birin olağan dijitalleşmeye ek olduğunu varsayar. Uygulama maliyetleri öncesidir.
A hypothetical 20 percent uniform fuel-price increase at fixed quantities. Fuel shares are 2023 World Bank/UN Comtrade observations; price and terms-of-trade changes are calculated percentages, not CPI forecasts. Coverage is the recorded fuel classification.|||Sabit miktarlarda varsayımsal yüzde 20 tekdüze yakıt fiyatı artışı. Yakıt payları 2023 Dünya Bankası/UN Comtrade gözlemleridir; fiyat ve dış ticaret haddi değişimleri hesaplanan yüzdelerdir, TÜFE öngörüsü değildir. Kapsam kayıtlı yakıt sınıflamasıdır.
Assumed production basket: net cost and customer price reductions in percent. Negative reductions mean increases. Pass-through is 60 percent; shocks are first-order sensitivities.|||Varsayımsal üretim sepeti: yüzde olarak net maliyet ve müşteri fiyatı azalışları. Negatif azalış artış demektir. Geçişkenlik yüzde 60; şoklar birinci dereceden duyarlılıklardır.
Illustrative input-output propagation: changes in percent relative to unit baseline prices. Coefficients are assumed, not a national input-output calibration.|||Örnek girdi-çıktı yayılımı: birim başlangıç fiyatına göre yüzde değişimler. Katsayılar varsayımdır; ulusal girdi-çıktı kalibrasyonu değildir.
GDP per employed person: 2023 World Bank baseline and the arithmetic equivalent of an assumed 3 percent improvement, in constant 2021 international dollars. This is neither wages nor a predicted AI effect; modeled employment and sector composition limit comparability.|||Çalışan başına GSYH: 2023 Dünya Bankası tabanı ve varsayımsal yüzde 3 iyileşmenin aritmetik eşdeğeri; sabit 2021 uluslararası doları. Ücret veya öngörülen yapay zekâ etkisi değildir; modellenmiş istihdam ve sektör bileşimi karşılaştırılabilirliği sınırlar.
Scenario|||Senaryo
Volume|||Hacim
Revenue|||Gelir
Cost|||Maliyet
Profit|||Kâr
Downside|||Olumsuz
Central|||Merkez
Expansion|||Genişleme
Case|||Durum
Level gain|||Düzey kazanımı
Annual gain|||Yıllık kazanım
Low|||Düşük
High|||Yüksek
Elasticity|||Esneklik
Capacity|||Kapasite
Unconstrained|||Sınırsız
Quintile|||Dilim
Baseline income|||İlk gelir
Broad gain|||Geniş kazanç
Broad \%|||Geniş \%
Concentrated gain|||Yoğun kazanç
Conc. \%|||Yoğun \%
Quantity ratio|||Miktar oranı
Consumer gain|||Tüketici kazancı
Producer gain|||Üretici kazancı
Total gain|||Toplam kazanç
Economy|||Ekonomi
GDP|||GSYH
Imports|||İthalat
Imports/GDP|||İthalat/GSYH
Capital released|||Serbest sermaye
Annual equivalent|||Yıllık eşdeğer
Token-specific|||Tokena özgü
Fuel/imports|||Yakıt/ithalat
Fuel/exports|||Yakıt/ihracat
Import price|||İthalat fiyatı
Terms of trade|||Dış ticaret haddi
Adoption|||Benimseme
Cost reduction|||Maliyet azalışı
Price reduction|||Fiyat azalışı
Low adoption|||Düşük benimseme
High adoption|||Yüksek benimseme
Fuel shock|||Yakıt şoku
FX shock|||Kur şoku
Combined shock|||Birleşik şok
Sector|||Sektör
Direct cost change|||Doğrudan maliyet değişimi
Network price change|||Ağ etkili fiyat değişimi
Energy|||Enerji
Logistics|||Lojistik
Manufacturing|||İmalat
Output per employed person|||Çalışan başına çıktı
Assumed additional output|||Varsayılan ek çıktı'''
TABLE_LABELS = dict(line.split('|||') for line in TABLE_PAIRS.splitlines())

def localize_tables():
    pattern = re.compile('|'.join(re.escape(s) for s in sorted(TABLE_LABELS,key=len,reverse=True)))
    for source in (BASE/'manuscript/tokenized_economy').glob('*table*.tex'):
        if source.name == 'information_table.tex':
            continue  # Both language tables are generated directly by the information model.
        original = source.read_text()
        translated = pattern.sub(lambda m:TABLE_LABELS[m[0]],original)
        # Numeric cells and mathematical expressions must survive localization unchanged.
        rows = lambda s: [re.findall(r'(?<![A-Za-z])[-\d][\d.,]*',line) for line in s.splitlines() if ' & ' in line]
        assert rows(original) == rows(translated),source
        (BASE/'manuscript/tokenized_economy_tr'/source.name).write_text(translated)

if __name__ == '__main__':
    localize_tables()
