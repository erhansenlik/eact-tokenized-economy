# Supporting Information

**Erhan Şenlik — AI, Tokenization and Welfare / Yapay Zekâ, Tokenizasyon ve Refah**

Bu ek, makaledeki hesapların ve iki dildeki PDF’lerin yeniden üretilmesi için gerekli malzemeyi içerir.

| Dizin / Dosya | İçerik |
|---|---|
| [data/](data/) | Hesap çıktıları, [yöntem](data/METHODOLOGY.md) ve [doğrulama kaydı](data/VALIDATION.md) |
| [resources/](resources/) | Kullanılan resmî veri yanıtları ve kaynak üstverileri |
| [code/](code/) | Senaryo hesapları, tablo, şekil ve PDF üretimi |
| [tests/](tests/) | Muhasebe özdeşlikleri, bağımsız sayısal kontroller ve dil eşliği sınamaları |
| [manuscript/](manuscript/) | İngilizce/Türkçe metin kaynakları, ortak kaynakça ve şekiller |
| [CITATION.cff](CITATION.cff) | Atıf bilgileri |

## Yeniden üretim

Bu dizinde, Python 3.11 veya üstü ile:

```sh
python3 -m pip install -r requirements.txt
python3 reproduce.py
```

Hesaplar ağ bağlantısı gerektirmez. PDF’leri de üretmek için `latexmk` ve Türkçe Babel, `natbib`, `xurl`, `lmodern`, `microtype` paketlerini içeren TeX Live gerekir:

```sh
python3 reproduce.py --pdf
```

Yalnız PDF derlemesi için:

```sh
python3 code/12_publish_papers.py
```

PDF’ler deponun `papers/` dizinine açıklayıcı dosya adlarıyla yazılır. `main.tex` yalnız derleme girişidir; `main.pdf` dağıtılan makale adı değildir.

Resmî gözlemler, araştırmacının varsayımları ve hesaplanan sonuçlar ayrı tutulur. Üçüncü taraf raporlarının tam metinleri yeniden dağıtılmaz; özgün kaynak adresleri ve incelenen kopyalara ait mevcut üstveriler korunur. Bu hesaplar gerçek token ihracı veya nedensel etki tahmini değildir.
