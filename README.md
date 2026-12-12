# YZ Düzenleme Takvimi: Türkiye ve AB

*English: AI Regulation Calendar: Türkiye and EU*

Sürüm 1.0.1 · Veri tarihi 12 Aralık 2026 · Yazar: Fevzi Ege Yurtsevenler (AltaySec)
Kalıcı adresler: [GitHub](https://github.com/fevziegeyurtsevenler/ai-regulation-calendar-tr-eu) · [Hugging Face](https://huggingface.co/datasets/AltaySec/ai-regulation-calendar-tr-eu)
Kod: Apache-2.0 · Veri: CC BY 4.0 · Hukuki görüş değildir.

![Yaklaşan tarihler](grafik/yaklasan.svg)

## Özet

Bu depo, yapay zekâ ve siber güvenlikle ilgili Türkiye ve AB düzenlemelerinin tarihlerini ve yükümlülüklerini makine okunur biçimde verir. İki tablo vardır: bir olay takvimi (tarih, kurum, belge, madde, olay türü, durum, kaynak bağlantısı) ve bir yükümlülük tablosu (sektör, kural, "ne istiyor"). Takvimi telefonuna ya da bilgisayarına `.ics` ile abone edebilirsin.

Bu bir hukuki görüş değildir. Kural ne istiyor, onu söyler. Kimin uyduğunu ya da nasıl uyulacağını söylemez.

**English summary.** A machine-readable calendar of AI and cybersecurity regulation dates for Türkiye and the EU, plus a sector x rule x "what it asks" table. Every row links to a source (mostly primary: Resmî Gazete, mevzuat.gov.tr, EUR-Lex, NIST, ETSI). The row texts were compiled by the author from their own research notes and then checked against the sources: on the data date a script re-read each source and searched for row-specific markers (article number, date, key phrase). On the data date 85 of 95 rows were verified by marker search; 10 rows carry `dogrulandi=false` (4 unreadable PDFs, 2 HTTP 403, 1 EUR-Lex no response, 1 date not printed in the source, 2 expected or undetermined), and 3 rows rely on a secondary source, all of them among those 10. So "every row is primary-sourced and re-read" does not hold. Rows that could not be read, whose date is not printed in the source, or whose date is only expected carry `dogrulandi=false`. The marker check does not prove every detail of a summary. Not legal advice. Code Apache-2.0, data CC BY 4.0.

## Neden önemli

- Düzenleme tarihleri sık değişiyor. AB, 2026/1744 sayılı tüzükle yüksek riskli sistemlerin tarihlerini öteledi; eski tarihler hâlâ eski sayfalarda duruyor olabilir.
- Türkiye'de kurallar tek yerde değil. BDDK, SPK, TCMB, SEDDK, Siber Güvenlik Başkanlığı ve KVKK ayrı metinler yayımlıyor. Sektör ve kural yan yana görünmüyor.
- Her satırı kaynak bağlantılı tek bir tablo, birçok sayfada aynı bilgiyi tutarlı tutmayı kolaylaştırır.

## Yöntem

1. **Kapsam.** Yapay zekâ sistemlerini ve bunları işleten kuruluşlara gelen siber güvenlik yükümlülüklerini içerir. Genel bilgi teknolojisi ve vergi kuralları dışarıda.
2. **Satırların kaynağı.** Satır içerikleri (olay özetleri, belge, madde, durum, "ne istiyor" metni) yazarın kendi araştırma notlarından derlendi ve ardından kaynaklara karşı yeniden okundu. Derleme betiği ve araştırma notları bu depoda yok; depodaki betikler doğrulamayı, şema denetimini, `.ics` dosyasını ve grafiği üretir. Bu yüzden `takvim.csv` ve `yukumlulukler.csv` bu depodan sıfırdan yeniden üretilemez.
3. **Kaynak sırası.** Birincil kaynak: Resmî Gazete, mevzuat.gov.tr, kurum siteleri, EUR-Lex, NIST, ETSI. İkincil kaynak (hukuk bürosu yazısı, haber, takip sitesi) yalnız birincil kaynak okunamadığında girer ve `kaynak_turu` ile etiketlenir. Kaynak türü bağlantıya göre verilir: aynı adres her satırda aynı türü taşır.
4. **Okuma.** Yayın gününde her satırın bağlantısı yeniden okunur (`betik/dogrula.py`). Betik sayfayı indirir, metne çevirir ve satıra bağlı belirteçleri arar. Belirteç; madde numarası, tarih ya da kuralın anahtar ifadesidir (`betik/belirtecler.json`). Hepsi bulunursa `dogrulandi=true`.
5. **Okunamayanlar.** Metin katmanı okunamayan PDF'ler, erişimi kapalı sayfalar ve belirteç bulunamayan satırlar `dogrulandi=false` kalır. Tarihi kaynakta basılı olmayıp kuraldan hesaplanan satırlar da `false` kalır. Sonuç nedeni `veri/dogrulama_kaydi.csv` içinde yazılıdır.
6. **Tahmini, beklenen ve doğrulanmamış tarihler.** Henüz yayımlanmamış ya da beklenen tarihler `tarih_kesinligi` ile işaretlenir (`aralık`, `tahmini`), `durum=bekleniyor` olur. Tarihi yalnız doğrulanamayan bir kaynaktan gelen satır `tarih_kesinligi=doğrulanmadı` alır ve `.ics` dosyasına girmez. Kaynağı bağlı bir zamanlaması olmayan satır `durum=belirsiz` olur. Bu satırlarda `dogrulandi` her zaman `false` kalır.
7. **Geçmiş silinmez.** Tarihi geçen olay `durum=geçti` olur. Süresi dolup bağlı işlemin kaydı bulunamayan olay `durum=belirsiz` olur; bu bir kurum hakkında hüküm değil, kayıt bulunamadığının notudur.
8. **Değişiklik kaydı.** Her değişiklik `CHANGELOG.md` içinde yazılır.

**Doğrulama sonucu (12 Aralık 2026).** 95 satırın 85'i kaynakta belirteçlerle doğrulandı (`dogrulandi=true`). 10 satır doğrulanmadı (`false`): 4'ünün Resmî Gazete PDF'sinden metin çıkarılamadı, 2'sinin kaynağı erişime kapalıydı (HTTP 403), 1'inde EUR-Lex yanıt vermedi (HTTP 202), 1'inin tarihi kaynakta basılı değil (kuraldan hesaplanıyor), 2'sinin zamanı beklenen ya da belirsiz. 3 satır ikincil kaynağa dayanır (takvimde 2, yükümlülüklerde 1); üçü de doğrulanmamış satırlar arasındadır. Bu yüzden "her satır birincil kaynaktan yeniden okundu" denemez. Kaynağın art arda isteklere 202 döndürdüğü satırlarda aynı günkü önceki okuma sonucu korunmuştur.

Belirteç denetimi sınırlıdır. Kaynakta madde numarasının ve anahtar ifadenin geçtiğini gösterir. Özet cümlesinin her ayrıntısını kanıtlamaz. Özetler kaynak metne bakılarak yazıldı; her ayrıntısı otomatik denetlenmedi.

## Veri

| Dosya | İçerik |
|---|---|
| `veri/takvim.csv` | Olay takvimi |
| `veri/yukumlulukler.csv` | Sektör x kural x "ne istiyor" |
| `veri/dogrulama_kaydi.csv` | Her satırın kaynağının okuma sonucu (HTTP kodu, sonuç, tarih) |
| `veri/ozet_sayim.csv` | Tarihli betimsel satır sayıları (sektör ve olay türü kırılımı) |
| `takvim.ics` | Takvim aboneliği. Yalnız tarihi kesin satırlar |
| `sema.json` | Alan tanımları ve izinli değerler (Frictionless Table Schema) |
| `betik/` | Doğrulama, şema denetimi, `.ics` ve grafik betikleri |

**`takvim.csv` alanları:** `kimlik`, `tarih`, `tarih_bitis`, `tarih_kesinligi` (kesin, tahmini, aralık, doğrulanmadı), `yargi` (TR, AB, ABD-NIST, uluslararası), `kurum`, `belge`, `madde`, `olay_turu` (yürürlük, uyum son günü, görüş son günü, yayın), `sektor`, `ozet`, `kaynak_url`, `kaynak_turu` (birincil, ikincil, haber), `erisim_tarihi`, `dogrulandi`, `durum` (geçti, gelecek, belirsiz, bekleniyor).

**`yukumlulukler.csv` alanları:** `kimlik`, `sektor` (BDDK, SPK, TCMB, SEDDK, kamu ve kritik altyapı, KVKK, AB YZ Yasası, ETSI EN 304 223, CRA), `yargi`, `kurum`, `belge`, `madde`, `ne_istiyor`, `kaynak_url`, `kaynak_turu`, `erisim_tarihi`, `dogrulandi`. Tam tanım `sema.json` içinde.

**Takvim aboneliği.** Kesin tarihli olaylar `takvim.ics` dosyasında. Takvim uygulamanda "adresten abone ol" deyip şu adresi gir:
`https://huggingface.co/datasets/AltaySec/ai-regulation-calendar-tr-eu/resolve/main/takvim.ics`

## Bulgular

Tarihli betimsel satır sayıları `veri/ozet_sayim.csv` dosyasındadır.

- **AB yüksek risk tarihleri kaydı.** 2026/1744 sayılı tüzük, Ek III kapsamındaki yüksek riskli sistemler için uygulama tarihini 2 Ağustos 2026'dan 2 Aralık 2027'ye, Ek I kapsamındakiler için 2 Ağustos 2028'e taşıdı. Eski tarihi veren sayfalar bu değişiklikten önceki metne dayanır.
- **Aralık 2026'daki iki AB tarihi.** 2 Aralık 2026'da m.5'e eklenen yeni yasaklar uygulanmaya başladı. Aynı gün, 2 Ağustos 2026'dan önce piyasaya çıkmış sentetik içerik üreten sistemler için m.50(2) geçişi bitti.
- **Türkiye'de ikincil düzenleme süreci.** 7545 sayılı Kanun'un Geçici m.1(6) hükmü, uygulamaya ilişkin düzenlemelerin bir yıl içinde çıkarılmasını öngörür. 7590 sayılı Kanunla eklenen Geçici m.2, ikincil düzenlemeler çıkarılana kadar mevcut düzenlemelerin uygulanmasına devam edilmesini söyler. Bu sürümün tarihinde, uygulama yönetmeliklerinin Resmî Gazete'de yayımlandığını gösteren bir kayıt bulunamadı; bu satır `durum=belirsiz` olarak işaretli. Yönetmelik metinlerinin görüşe açıldığı bilgisi yalnız ikincil bir kaynakta yazıyor ve doğrulanamadı; ilgili satır `tarih_kesinligi=doğrulanmadı` taşır ve `.ics` dosyasına girmez.
- **Birincil metni okunamayan kaynaklar var.** Bazı Resmî Gazete PDF'lerinden metin çıkarılamadı ve bir hukuk bürosu sayfası erişime kapalıydı. Bu satırlar `dogrulandi=false` kalır; satır metinlerinde sayısal ayrıntı yalnız kaynaktan okunabildiyse yer alır.
- **Yakın tarihli kapanışlar.** NIST'in iki ilk kamu görüşü sürümü için görüş süreleri Aralık 2026 ve Şubat 2027'de kapanıyor. SPK tebliğinde m.29(3) için geçiş süresi 31 Aralık 2026'da sona eriyor.
- **Tarafsız dil.** Yükümlülük tablosu kuralın ne istediğini yazar. Bir kuruluşun ya da ürünün kurala uyup uymadığı bu veri setinin konusu değildir.
- **Standart yayını bekleniyor.** AB'nin YZ sistemleri için siber güvenlik standardı olarak hazırlanan prEN 18282'nin yayın tarihi bu sürümde kesin değil.

## Görseller

Grafikler SVG dosyasıdır ve `docs/grafik/tr/` klasöründe yer alır.

![Takvim satırlarının yıllara göre dağılımı](docs/grafik/tr/yil-dagilimi.svg)

![Olay takviminde kurumlara göre satır sayısı](docs/grafik/tr/kurum-dagilimi.svg)

![12 Aralık 2026 sonrası tarihli olaylar](docs/grafik/tr/yaklasan.svg)

## Figures

The charts are SVG files in `docs/grafik/en/`.

![Calendar rows by year](docs/grafik/en/yil-dagilimi.svg)

![Calendar rows by issuing body](docs/grafik/en/kurum-dagilimi.svg)

![Events dated after December 12, 2026](docs/grafik/en/yaklasan.svg)

## Sınırlar ve bilinen yanlılıklar

- Hukuki görüş değildir. Bir yükümlülüğün size uygulanıp uygulanmadığına avukatınız karar verir.
- Seçim yanlılığı var: kapsam, yapay zekâ ve siber güvenlik yükümlülükleri ile sınırlı ve bu alanda sık sorulan sektörlerden (banka, sermaye piyasası, ödeme, sigorta, kamu ve kritik altyapı, kişisel veri) oluşuyor. Tüm düzenlemeleri kapsamaz.
- Tarih ve madde numaraları kaynağın yayın günündeki hâlidir. Sonradan değişiklik olabilir; `erisim_tarihi` bunu gösterir.
- Özetler kısaltmadır. Bağlayıcı olan kaynak metindir.
- `dogrulandi=true` yalnız kaynağın o gün okunduğunu ve belirteçlerin (tarihli satırlarda tarihin kaynakta basılı biçimi dahil) bulunduğunu söyler. Tarih kesin ya da aralık olabilir.
- Bazı kaynaklar (SEDDK bilgi sistemleri düzenlemesi, TCMB'nin 2023 değişikliği, DORA ve NIS2) bu sürümde taranmadı.
- Üçüncü taraf metinleri yeniden dağıtılmaz. Yalnız kısa özet ve bağlantı verilir.
- ETSI EN 304 223 satırları (sektör `ETSI EN 304 223`) telifli bir standardın madde numaralarını ve kısa özetlerini taşır. Bu satırların CC BY 4.0 kapsamında yeniden kullanılabilirliği hukuken incelenmedi; bu satırları yeniden dağıtmadan önce ETSI'nin koşullarına bakın.

**Çıkar beyanı.** AltaySec YZ güvenliği hizmeti ve ürünü satar.

## Doğrulama ve türetilmiş dosyalar

Aşağıdaki betikler doğrulamayı ve türetilmiş dosyaları üretir. Tabloların kendisi (`takvim.csv`, `yukumlulukler.csv`) yazarın derlemesidir ve bu betiklerle sıfırdan üretilmez.

```bash
git clone https://github.com/fevziegeyurtsevenler/ai-regulation-calendar-tr-eu
cd ai-regulation-calendar-tr-eu
python3 betik/kontrol.py          # şema denetimi
python3 betik/dogrula.py          # kaynakları yeniden okur, veri/dogrulama_kaydi.csv yazar
python3 betik/dogrula.py --yaz    # aynı + dogrulandi ve erisim_tarihi alanlarını günceller
python3 betik/ics_uret.py         # takvim.ics üretir
python3 betik/grafik.py           # grafik/yaklasan.svg ve .png (matplotlib)
```

Not: EUR-Lex gibi bazı siteler art arda isteklerde 202 (bekleme) döndürür; `dogrula.py` bu satırları `okunamadi` yazar. Sonucu karşılaştırırken `veri/dogrulama_kaydi.csv` içindeki HTTP kodlarına bakın.

Gereksinim: Python 3, `curl`, `pdftotext` (poppler). `dogrula.py` yalnız herkese açık sayfaları okur; hesap ya da anahtar kullanmaz.

## Lisans

- Kod (`betik/`): Apache-2.0, `LICENSE`.
- Veri (`veri/`, `takvim.ics`, `sema.json`): CC BY 4.0, `LICENSE-DATA`.
- Kaynak metinler yeniden dağıtılmaz; her kaynağın kendi kullanım koşulu geçerlidir. EUR-Lex içeriğinin yeniden kullanımı kaynak gösterilerek yapılır.

## Atıf

`CITATION.cff` dosyasına bak. Kısa biçim:

> Yurtsevenler, F. E. (2026). *YZ Düzenleme Takvimi: Türkiye ve AB* (Sürüm 1.0.1) [Veri seti]. AltaySec. https://huggingface.co/datasets/AltaySec/ai-regulation-calendar-tr-eu

Düzeltme önerisi için [GitHub'da bir "issue" aç](https://github.com/fevziegeyurtsevenler/ai-regulation-calendar-tr-eu/issues). Satır kimliğini ve doğru kaynak bağlantısını yaz.
