# Alih Aksara Kawi

Kode sumber situs **[aksara.terus.in/kawi](https://aksara.terus.in/kawi/)**: alat gratis untuk menulis aksara Kawi (aksara Jawa Kuno), aksara prasasti dan lontar Nusantara.

- **Alih aksara**: ubah tulisan Latin ke aksara Kawi dan sebaliknya, dengan ejaan ilmiah Jawa Kuno (ā ī ū ĕ ṛ ṅ ñ ṭ ḍ ṇ ś ṣ ṁ ḥ) atau ketikan mudah (`aa` → ā, `ng` → ṅ, `.t` → ṭ). Pasangan, layar (repha), cĕcak, dan wignyan ditulis otomatis. Bawaannya tanpa spasi seperti di prasasti.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Kutipan**: kakawin dan prasasti dalam aksara Kawi.
- **Tabel huruf**: swara, wyañjana, pasangan, sandhangan, angka, dan pada.

Aksara ditampilkan dengan font Noto Sans Kawi (Unicode 15).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js`. `index.html` dibangun oleh `_alat/buat-kawi.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa); ubah skrip itu, jangan `index.html` langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
