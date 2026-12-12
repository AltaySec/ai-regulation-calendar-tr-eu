# Değişiklik günlüğü

Biçim: [Keep a Changelog](https://keepachangelog.com/tr/1.1.0/). Sürümleme: anlamsal sürümleme.

## [1.0.1] - 2026-12-12

Kaynak ve yöntem düzeltmeleri.

- Yöntem sayılarla yeniden yazıldı: her satırın "birincil kaynaklı ve yeniden okundu" olduğu ifadesi sayılarla değiştirildi. Kaç satırın belirteçlerle doğrulandığı, kaçının ikincil kaynağa dayandığı ve kaçının neden doğrulanamadığı README'de yazıyor. Tablonun yazarın araştırma notlarından derlenip kaynaklara karşı yeniden okunduğu açıkça belirtildi; "Tekrar üretme" bölümü "Doğrulama ve türetilmiş dosyalar" olarak daraltıldı.
- `takvim.ics` başlığından "birincil" ifadesi çıkarıldı; her olayın açıklamasına durum eklendi.
- EUR-Lex'in art arda isteklere 202 döndürdüğü satırlarda aynı günkü önceki okuma sonucu korundu; TK-049 yeni EUR-Lex bağlantısıyla okunamadı ve `dogrulandi=false`.
- K13 ve TK-033 için kaynak türü aynı adrese göre tutarlı (birincil) yapıldı; K13 metnindeki iç not çıkarıldı.
- K4: "ihracat" yerine "yurt dışına satış" ve izne tabi ürünlerde Başkanlık onayı koşulu yazıldı.
- K6: kaynağı okunamayan sayısal ifadeler (süreler, sektör sayısı) çıkarıldı. TK-038 `tarih_kesinligi=doğrulanmadı` oldu ve `takvim.ics` dosyasından çıktı.
- TK-027: "gecikti" yerine `durum=belirsiz`; 7590 sayılı Kanun'un Geçici m.2'sine TK-031 üzerinden atıf eklendi. `durum` değer kümesi: geçti, gelecek, belirsiz, bekleniyor.
- TK-043: dayanaksız 2027 aralığı `durum=belirsiz` olarak işaretlendi.
- TK-049: m.111(2) koşulu (önemli tasarım değişikliği) eklendi, kaynak EUR-Lex'e alındı.
- A9: kaynakta olmayan uygulama tüzüğü numarası çıkarıldı. K7: madde alanı SSS belgesine göre düzeltildi.
- `dogrula.py` ve `ics_uret.py` açıklamaları kodla eşitlendi; tahmin kontrolü tek biçimde tanımlandı. 2 Aralık 2026 tarihleri geçmiş zamanla yazıldı.
- ETSI EN 304 223 satırlarının lisans sınırı README'ye yazıldı.
- README, CITATION.cff ve veri kartına kalıcı adresler eklendi.

## [1.0.0] - 2026-12-12

İlk yayın.

- Olay takvimi: kesin, tahmini ve aralık tarihli satırlar; geçmiş tarihler silinmez.
- Yükümlülük tablosu: BDDK, SPK, TCMB, SEDDK, kamu ve kritik altyapı, KVKK, AB YZ Yasası, ETSI EN 304 223 ve CRA.
- Her satır için kaynak bağlantısı, okuma tarihi ve `dogrulandi` alanı. Okunamayan kaynaklar ve tahmini tarihler `false`.
- `veri/dogrulama_kaydi.csv`, `takvim.ics`, `sema.json`, doğrulama ve şema betikleri, yaklaşan tarihler grafiği.
