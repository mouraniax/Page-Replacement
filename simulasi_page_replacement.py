"""Simulasi Page Replacement: FIFO vs LRU (CLI)."""


def fifo(refs, n_frame):
    """Page replacement FIFO. Mengembalikan (jumlah_fault, jejak)."""
    frame, fault, jejak = [], 0, []
    for r in refs:
        hit = r in frame
        if not hit:
            fault += 1
            if len(frame) == n_frame:
                frame.pop(0)          # korban: halaman paling lama di memori
            frame.append(r)
        jejak.append((r, list(frame), hit))
    return fault, jejak


def lru(refs, n_frame):
    """Page replacement LRU. Mengembalikan (jumlah_fault, jejak)."""
    frame, fault, jejak = [], 0, []   # urutan: kiri = paling lama tidak dipakai
    for r in refs:
        hit = r in frame
        if hit:
            frame.remove(r)           # perbarui urutan penggunaan
            frame.append(r)
        else:
            fault += 1
            if len(frame) == n_frame:
                frame.pop(0)          # korban: halaman paling lama tidak dipakai
            frame.append(r)
        jejak.append((r, list(frame), hit))
    return fault, jejak


def tampilkan(nama, jejak, fault, total):
    print(f"\n=== {nama} ===")
    print(f"{'Ref':<5}{'Isi Frame':<22}Status")
    for r, frame, hit in jejak:
        print(f"{r:<5}{str(frame):<22}{'HIT' if hit else 'FAULT'}")
    hit = total - fault
    print(f"Page Fault: {fault} | Page Hit: {hit} | "
          f"Fault Rate: {fault / total * 100:.2f}%")


def main():
    n_frame = int(input("Jumlah frame            : "))
    refs = [int(x) for x in input("Urutan referensi (spasi): ").split()]
    hasil = {}
    for nama, fungsi in (("FIFO", fifo), ("LRU", lru)):
        fault, jejak = fungsi(refs, n_frame)
        tampilkan(nama, jejak, fault, len(refs))
        hasil[nama] = fault
    print("\n=== PERBANDINGAN ===")
    for nama, fault in hasil.items():
        print(f"{nama:<5}: {fault} fault dari {len(refs)} referensi")
    if hasil["FIFO"] == hasil["LRU"]:
        print("Kedua algoritma menghasilkan page fault yang sama.")
    else:
        lebih_baik = min(hasil, key=hasil.get)
        print(f"Page fault paling sedikit: {lebih_baik}")


if __name__ == "__main__":
    main()
