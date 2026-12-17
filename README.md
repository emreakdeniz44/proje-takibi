# Proje Takibi

Projelerdeki çalışmaları, sorunları ve yol haritasını takip etmek için tek sayfalık bir web aracı. Türkçe arayüz, kurulum gerektirmez. PC'de ve telefonda çalışır.

**Bu repoda veri yoktur.** Veriler her cihazın tarayıcısında ve (isteğe bağlı) private bir GitHub reposunda tutulur.

## Özellikler
- Projeler → başlıklar → konular (statü, başlangıç, bitiş, son düzenleme)
- Konu türleri ve düzenlenebilir şablonlar (Manevra, Anomali, Operasyon desteği…)
- Word benzeri zengin metin editörü, tarihli notlar, konu–konu bağlantıları, dosya ekleri (≤5 MB)
- Tam metin arama, tür/statü filtreleri, koyu tema
- Excel'e dışa aktar / Excel'den içe aktar (ekler Excel'e gömülür)
- Notion "Markdown & CSV" dışa aktarımını içe alma
- GitHub senkronizasyonu: veri private bir repoda `data/state.json` ve `data/files/` altında; her kayıt bir commit, çakışmada uyarı

## Kurulum (tek seferlik)
1. Bu repoyu **public** yapın: Settings → General → Danger Zone → Change visibility → Public. (Bu repoda veri yok.)
2. GitHub Pages'i açın: Settings → Pages → Source: *Deploy from a branch*, Branch: `main`, klasör `/ (root)` → Save.
   Birkaç dakika sonra uygulama `https://emreakdeniz44.github.io/proje-takibi/` adresinde açılır.
3. Veri reposu: `proje-takibi-veri` (private). **Private kalmalı.**
4. Token oluşturun: GitHub → sağ üst profil → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** → *Generate new token*
   - Token name: `Proje Takibi`, Expiration: istediğiniz süre (ör. 1 yıl)
   - Repository access: **Only select repositories** → `proje-takibi-veri`
   - Permissions → Repository permissions → **Contents: Read and write** (Metadata: Read otomatik gelir)
   - *Generate token* → çıkan `github_pat_…` değerini kopyalayın (bir daha gösterilmez).
5. Uygulamada ⋯ → **GitHub senkronizasyonu** → token'ı yapıştırın → *Kaydet ve bağlan*. Her cihazda (PC, telefon) bir kez yapılır.

Telefonda adresi açıp tarayıcı menüsünden **Ana ekrana ekle** derseniz uygulama gibi açılır.

## Geliştirme
Kaynak `src/app.html`. `python3 build.py` SheetJS'i (`vendor/xlsx.full.min.js`, Apache-2.0) gömerek `index.html`'i üretir.
