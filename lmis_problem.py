"""Mencari Largest Monotonically Increasing Subsequence (naik ketat)."""

import argparse
from bisect import bisect_left
from pathlib import Path


CONTOH = [4, 1, 13, 7, 0, 2, 8, 11, 3]


def cari_lmis(angka):
    """Kembalikan indeks (mulai dari 0) satu LMIS dalam O(n log n)."""
    ekor = []  # Ekor terkecil untuk setiap panjang subsequence.
    indeks_ekor = []
    pendahulu = [-1] * len(angka)

    for i, nilai in enumerate(angka):
        posisi = bisect_left(ekor, nilai)
        if posisi > 0:
            pendahulu[i] = indeks_ekor[posisi - 1]

        if posisi == len(ekor):
            ekor.append(nilai)
            indeks_ekor.append(i)
        else:
            ekor[posisi] = nilai
            indeks_ekor[posisi] = i

    # Telusuri pendahulu agar hasil tetap mengikuti urutan input asli.
    hasil = []
    indeks = indeks_ekor[-1] if indeks_ekor else -1
    while indeks != -1:
        hasil.append(indeks)
        indeks = pendahulu[indeks]
    return hasil[::-1]


def baca_angka(teks):
    """Terima bilangan bulat dengan pemisah spasi, koma, atau baris baru."""
    bagian = teks.replace(",", " ").split()
    if not bagian:
        raise ValueError("Masukkan minimal satu bilangan bulat.")
    try:
        return [int(item) for item in bagian]
    except ValueError:
        raise ValueError("Input hanya boleh berisi bilangan bulat, spasi, dan koma.") from None


def main():
    parser = argparse.ArgumentParser(
        description="Cari subsequence naik ketat terpanjang (LMIS)."
    )
    parser.add_argument("angka", nargs="*", type=int, help="bilangan bulat dipisahkan spasi")
    parser.add_argument("-f", "--file", type=Path, help="baca bilangan dari file teks UTF-8")
    args = parser.parse_args()

    if args.file is not None:
        if args.angka:
            parser.error("Pilih input argumen atau --file, jangan keduanya.")
        try:
            angka = baca_angka(args.file.read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeError, ValueError) as error:
            parser.error(f"Tidak dapat membaca input: {error}")
    elif args.angka:
        angka = args.angka
    else:
        print("=== Largest Monotonically Increasing Subsequence ===")
        print("Masukkan bilangan bulat, pisahkan dengan spasi atau koma.")
        print("Tekan Enter untuk contoh dari slide, atau ketik q untuk keluar.")
        while True:
            try:
                teks = input("Urutan: ").strip()
                if teks.lower() == "q":
                    return
                angka = baca_angka(teks) if teks else CONTOH.copy()
                break
            except ValueError as error:
                print(f"Input tidak valid: {error} Silakan coba lagi.")
            except (EOFError, KeyboardInterrupt):
                print("\nProgram selesai.")
                return

    indeks = cari_lmis(angka)
    print("\nUrutan awal :", angka)
    print("Panjang LMIS:", len(indeks))
    print("LMIS        :", [angka[i] for i in indeks])
    print("Posisi      :", [i + 1 for i in indeks], "(dihitung mulai dari 1)")


if __name__ == "__main__":
    main()
