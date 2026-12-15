import sys
import iseng

if __name__ == "__main__":
    hasil_lisensi = iseng.verifikasi_lisensi()

    if hasil_lisensi is not None:
        lisensi_user, tipe_lisensi, expiration = hasil_lisensi
        iseng.header(lisensi_user, tipe_lisensi, expiration)
        iseng.menu_utama()
    else:
        print("\nProgram dihentikan karena akses ditolak.")
        sys.exit()