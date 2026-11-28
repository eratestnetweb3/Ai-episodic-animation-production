# Onboarding 3 akun Muse

Konfigurasi default:

- `muse_01`: storyboard, character lock, dan background.
- `muse_02`: produksi dan render preview.
- `muse_03`: audio, frame review, dan QC.

Setiap akun wajib memiliki browser profile, session store, dan output directory sendiri. Jangan pernah memakai satu cookie store untuk dua akun.

## Yang perlu disiapkan nanti

1. Server/VM persisten.
2. Login manual akun Muse 1, 2, dan 3 pada profile masing-masing.
3. Endpoint worker HTTPS atau adapter browser untuk setiap akun.
4. Secret session disimpan di server secret manager, bukan di GitHub public repository.
5. Uji `DRY_RUN` melalui Telegram.
6. Uji satu job non-render per akun.
7. Uji approval gate sebelum preview/render.

Tidak ada password atau cookie yang perlu dikirim di Telegram. Pengguna cukup memberikan alias non-rahasia dan, bila diperlukan, melakukan login manual pada browser worker melalui sesi takeover yang aman.
