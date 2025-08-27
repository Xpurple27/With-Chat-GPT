# With-Chat-GPT

All in this repo create with me and chat GPT

## AI Assistant

A simple command-line AI assistant is available in `assistant.py`.

### Menjalankan

```bash
python assistant.py
```

Perintah contoh:
- `jam berapa sekarang` menampilkan waktu.
- `tanggal hari ini` menampilkan tanggal.
- `ingatkan saya untuk <tugas>` menambah pengingat.
- `apa itu <topik>` mencoba mengambil ringkasan dari Wikipedia.

Ketik `keluar` untuk menghentikan program.

## Antarmuka Web

Halaman `index.html` menyediakan antarmuka sederhana dengan HTML dan CSS.
Gambar `static/assistant_mood.svg` menampilkan mood ceria dari asisten.

### Menjalankan Secara Lokal

```bash
pip install -r requirements.txt
python api/assistant.py
```

Buka `http://localhost:5000` di browser dan mulai chat.

### Deploy ke Vercel

1. Instal [Vercel CLI](https://vercel.com/cli) dan login.
2. Jalankan `vercel` di folder proyek ini.
3. Vercel akan membangun fungsi `api/assistant.py` dan menyajikan file statis.

