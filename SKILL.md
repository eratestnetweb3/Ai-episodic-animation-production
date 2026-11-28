---
name: muse-episodic-animation-production
description: Use when creating, revising, or auditing episodic Muse animation videos that need character lock, voice lock, storyboard-first production, dialogue-motion synchronization, natural object interaction, preview gates, and frame/audio QC across shots or episodes.
---

# Muse Episodic Animation Production

Gunakan skill ini untuk workflow produksi yang dapat diaudit. Fokuskan satu episode sampai preview disetujui; jangan memulai episode berikutnya lebih dulu.

## Prinsip wajib

- Pertahankan semua versi lama. Buat folder/output versi baru; jangan menimpa v3, v4, `char-rev`, `audio-rev`, atau file final.
- Gunakan character sheet 360° yang sudah diaudit sebagai sumber kebenaran untuk wajah, proporsi, tinggi relatif, rambut, warna/material, pakaian, sepatu, tangan/jari, dan aksesori.
- Jika user menetapkan video lama sebagai baseline, gunakan baseline itu untuk identitas visual dan audio, tetapi catat konflik dan jangan menyalin gerakan yang bertentangan dengan naskah.
- Kunci voice ID, speed, timbre, pitch, aksen, dan mapping speaker. Jangan mengganti voice tanpa persetujuan eksplisit.
- Saat Alya berbicara hanya suara/mulut Alya aktif; saat Cindy berbicara hanya suara/mulut Cindy aktif. Tidak boleh overlap, voice drift, atau suara masuk ke karakter lain.
- Jangan menyatakan lip-sync fonem LOLOS sebelum ada frame render aktual yang membuktikannya.
- Jangan menyatakan video final sebelum user menonton preview draft dan menyetujuinya.
- Jangan upload/publish ke storage publik, YouTube, atau platform lain tanpa persetujuan eksplisit.

## Workflow produksi

### 1. Intake dan baseline

Kumpulkan atau temukan naskah/transcript, video baseline bila ada, character sheet, background/location sheet, object map, audio/voice manifest, dan SOP proyek. Catat resolusi, aspect ratio, fps, durasi, codec, serta folder versi. Jika ada sumber yang kurang, tandai `NOT VERIFIABLE`; jangan mengarang status.

Pisahkan fungsi baseline: identity/appearance reference, audio reference, camera/motion reference, atau style reference. Hindari memakai frame acak sebagai desain karakter bila character sheet kanonik sudah tersedia.

### 2. Character lock

Audit tiap karakter pada depan, 3/4, samping, belakang, dan close-up. Periksa wajah, proporsi, tinggi relatif, rambut, warna/material, ekspresi dasar, pose netral, pakaian, sepatu, kaus kaki, aksesori, tangan, dan jari. Buat laporan per item dengan `LOLOS`, `GAGAL`, atau `TIDAK DAPAT DIVERIFIKASI`, beserta sudut/frame sumber.

Jika ada kegagalan, buat sheet versi baru dan audit ulang. Setelah semua lolos, catat `CHARACTER SHEET LOCKED` dan gunakan identity block serta negative prompt yang sama pada setiap shot. Jangan membuat desain baru diam-diam.

### 3. Voice lock dan transcript

Kunci mapping `speaker → voice ID → speed`. Pecah audio per speaker menjadi track terpisah: Alya, Cindy, music, SFX, ambience. Transcript harus memiliki dialog verbatim, speaker, timecode, durasi, dan beat aksi. Jangan menambahkan dialog improvisasi.

Gunakan guard band antardialog. Dialog karakter nonaktif harus mute, bukan sekadar dikecilkan. Audio mix harus diuji untuk overlap, potongan kata, speaker mapping, ducking, loudness, clipping, kejernihan, dan timeline continuity.

### 4. Storyboard dan story-object map

Buat storyboard sebelum render. Untuk setiap shot tulis nomor, timecode/durasi, ukuran shot/lensa, satu gerakan kamera, blocking, arah pandang, ekspresi, gerak tangan/benda, dialog dan speaker, SFX/ambience/music, continuity in/out, dan acceptance check.

Buat story-object map untuk setiap benda penting: lokasi awal, pemilik/pengguna, perpindahan, keadaan sebelum/sesudah, dan shot yang membuktikan perpindahan. Setiap pengambilan benda wajib divisualkan sebagai:

`attention → reach → contact → grasp → use → release/put-down`

Tolak benda teleport, benda hilang tanpa sebab, tangan menembus benda, atau gerakan generik yang tidak mendukung sebab-akibat cerita.

### 5. Dry-run sync QC

Sebelum render, simulasi timeline dialog, gestur, blocking, camera cut, SFX, dan state benda. Untuk adegan cuci tangan, pertahankan urutan: buka keran → basahi kedua tangan → matikan keran sebelum menggosok → ambil/genggam sabun → gunakan → letakkan → gosok telapak, punggung, sela jari, ibu jari, ujung kuku → bilas sampai busa hilang → matikan keran → ambil dan gunakan handuk → letakkan/kembalikan handuk → angkat tangan bersih → ambil pisang → baru makan.

Tutup semua pelanggaran sebelum render. Dry-run adalah validasi rencana, bukan bukti lip-sync atau kualitas frame final.

### 6. Gate biaya dan render

Sebelum render yang memakai anggaran/kuota baru, tampilkan kebutuhan biaya dan minta persetujuan eksplisit. Jangan menganggap tombol, pilihan sebelumnya, atau status Muse sebagai persetujuan user.

Setelah gate character, voice, storyboard, object map, dry-run, dan audio mix lolos serta biaya disetujui, buat hanya satu `DRAFT/PREVIEW AWAL`. Jangan langsung melakukan rangkaian revisi otomatis.

### 7. QC preview aktual

Unduh file dan verifikasi tautan/lampiran dapat diputar. Periksa metadata dengan `ffprobe`, decode penuh, lalu QC frame-by-frame dan audio timeline-level. Audit identitas karakter, latar/properti, blocking, setiap tahap interaksi benda, urutan cuci tangan, speaker separation, mulut speaker versus non-speaker, serta sinkronisasi dialog, ekspresi, gerak, SFX, dan musik.

Tulis hasil per item sebagai `LOLOS`, `GAGAL`, atau `TIDAK DAPAT DIVERIFIKASI`, dengan timecode/frame dan bukti. Kirim preview kepada user sebagai draft terlebih dahulu. Tunggu feedback sebelum revisi. Episode berikutnya tetap `HOLD` sampai episode aktif disetujui.

## Koneksi Telegram dari HP

Jika user ingin mengendalikan beberapa sesi Muse dari satu akun Telegram, gunakan Telegram hanya sebagai command router. Alias seperti `@muse_storyboard`, `@muse_audio`, `@muse_produksi`, dan `@muse_qc` harus mengarah ke worker terisolasi.

HP hanya dipakai untuk mengirim pesan. Bot berjalan di server/cloud yang selalu aktif. Alur setup:

1. Buat bot Telegram melalui `@BotFather` dan simpan token sebagai secret.
2. Tambahkan bot ke chat pribadi/grup privat.
3. Tetapkan `ALLOWED_CHAT_ID` agar hanya chat user yang dapat mengirim perintah.
4. Jalankan router dengan `DRY_RUN=true`.
5. Uji tag dan status tanpa menjalankan render.
6. Hubungkan tiap alias ke worker dengan endpoint internal privat.
7. Pisahkan browser profile/cookie store dan output folder per worker.
8. Tahan render kecuali pesan memuat approval eksplisit.

Jangan menyimpan password/cookie Muse di Telegram atau bot pihak ketiga. Jangan mengklaim ada API multi-akun Muse resmi jika belum diverifikasi. Jika tidak ada API resmi, gunakan adapter worker yang dikendalikan sesuai izin dan simpan sesi secara terisolasi.

Contoh perintah:

```text
@muse_storyboard buat storyboard Episode 1 v5, jangan render
@muse_audio cek speaker separation Alya dan Cindy
@muse_qc audit storyboard terbaru
@muse_produksi APPROVED RENDER preview draft Episode 1 v5
```

## Template instruksi ke Muse

Selalu sebut versi sumber dan output yang diminta:

1. `Gunakan hanya [sumber terkunci]...`
2. `Jangan menimpa [versi lama]...`
3. `Buat [artefak tahap ini], jangan lanjut ke [tahap berikutnya]...`
4. `Tampilkan path/nama file dan status LOLOS/GAGAL/TIDAK DAPAT DIVERIFIKASI...`
5. `Jika gate belum lolos, HOLD; jangan mengklaim final.`

## Output standar

Minimal hasilkan atau minta artefak berikut dalam folder versi baru:

- `CHARACTER-SHEET-FINAL-<version>.md`
- `QC-SHEET-<version>.md`
- `TRANSCRIPT-<version>.md`
- `STORYBOARD-<version>.md`
- `STORY-OBJECT-MAP-<version>.md`
- `DRY-RUN-SYNC-QC-<version>.md`
- `AUDIO-MIX-NOTES-<version>.md`
- `QC-AUDIO-<version>.md`
- `QC-REPORT-<version>.md`
- `GATE-DECISIONS-<version>.md`
- satu video `DRAFT/PREVIEW` dengan metadata dan laporan status.
