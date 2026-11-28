# Telegram–GitHub–Muse Orchestrator

Fondasi ini membuat Telegram menjadi remote control, GitHub menjadi dispatcher, dan worker persisten menjadi tempat sesi Muse dijalankan. Koneksi akun Telegram dan login Muse belum diaktifkan sampai kredensial dan endpoint worker diberikan.

## Alur

1. Bot menerima pesan bertag, misalnya `@muse_storyboard buat storyboard Episode 1`.
2. Router memvalidasi chat ID, alias, dan approval gate.
3. Router mengirim `repository_dispatch` ke GitHub.
4. GitHub Actions memilih endpoint berdasarkan alias.
5. Worker terisolasi menerima job dan menjalankan adapter Muse/API.

## Secret yang diperlukan

Di server bot: `TELEGRAM_BOT_TOKEN`, `ALLOWED_CHAT_ID`, `GITHUB_TOKEN`, dan `DRY_RUN`. Di GitHub repository secrets: `MUSE_*_WORKER_URL` dan `WORKER_SHARED_SECRET`.

Jangan masukkan password Muse, cookie browser, token Telegram, atau API key ke file publik, commit, pesan Telegram, atau log Actions.

## Mode awal

Jalankan dengan `DRY_RUN=true`. Uji hanya routing dan validasi. Setelah worker benar-benar tersedia, ubah ke `false`, pasang endpoint HTTPS, dan lakukan login Muse secara manual pada profile browser worker yang terisolasi.

## Approval gate

Perintah yang mengandung render, generate video, upload, publish, atau delete ditahan kecuali pesan yang sama memuat `APPROVED`, `approve`, `DISETUJUI`, atau `setujui`. Episode baru juga sebaiknya ditahan sampai QC dan persetujuan episode sebelumnya tercatat di worker.

## Contoh perintah

```text
@muse_storyboard buat storyboard Episode 1 berdasarkan naskah terbaru
@muse_character cek character lock Alya dan Cindy
@muse_qc jalankan QC frame-by-frame pada preview v3
@muse_produksi render preview v4 APPROVED
```

## Yang masih perlu disambungkan

- BotFather token dan chat ID privat.
- Satu VM/cloud persisten untuk bot polling.
- Worker/adapter per akun Muse, masing-masing dengan browser profile dan folder output terpisah.
- Endpoint HTTPS worker dan shared secret.
- Uji dry-run, uji satu akun, baru kemudian tambah akun lain.
