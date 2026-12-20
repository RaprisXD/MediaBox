

# MediaBox
MediaBox adalah script untuk mendownload video dari sosmed seperti ig, fb, yt, twitter & tiktok. Bisa play musik dari YouTube sebagai latar belakang juga, ada di menu YouTube. Gratis download & tanpa iklan


## Instalasi & Cara Menjalankan

> **Catatan:** Pastikan Anda menjalankan perintah di direktori utama Termux (`cd ~`), jangan di penyimpanan internal (`/sdcard`), serta menggunakan **Python 3.14**.

## Perizinan folder
```bash
termux-setup-storage
```
klik setuju/allow

## Perintah untuk install dari awal 
> **Catatan:** kalo sebagian modul udah pernah di install, skip aja, cukup install modul yang belum pernah di install
```bash
cd ~
pkg update
pkg upgrade -y
pkg install python -y
pkg install mpv -y
pkg install libjpeg-turbo
pkg install zlib -y
pkg install ffmpeg -y
pkg install git -y
pip install yt-dlp
pip install requests
pip install mutagen
pip install pillow
git clone https://github.com/RaprisXD/MediaBox
cd MediaBox
python run.py
```

## Update
```bash
cd MediaBox
git pull
```

<img width="1080" height="2400" alt="1000421351" src="https://github.com/user-attachments/assets/485997b2-08bc-4bb3-b6ee-ee353545626e" />
<img width="1080" height="2400" alt="1000420925" src="https://github.com/user-attachments/assets/53eac8c6-f795-40db-9d7d-122c32f48596" />
<img width="1080" height="2400" alt="1000420924" src="https://github.com/user-attachments/assets/d97a99c3-27bd-408b-bd0d-721048a475a1" />
