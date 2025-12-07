def bubble_sort_descending(arr):
    n = len(arr)
    # Loop melalui semua elemen array
    for i in range(n):
        # Setiap pass akan menempatkan elemen terbesar ke posisi yang benar di akhir (atau awal, tergantung arah)
        for j in range(0, n - i - 1):
            # Karena kita ingin urutkan DARI BESAR KE KECIL (Descending), 
            # kita menukar elemen jika elemen saat ini (arr[j]) LEBIH KECIL dari elemen berikutnya (arr[j+1]).
            # Tujuannya agar elemen yang lebih besar "menggelembung" ke kiri/depan.
            if arr[j] < arr[j + 1]:
                # Melakukan pertukaran (swap)
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Data angka yang harus diurutkan
data_angka = [12, 45, 5, 67, 32, 66, 78, 10, 17, 9]

print(f"Data Awal: {data_angka}")

# Panggil fungsi pengurutan
data_terurut = bubble_sort_descending(data_angka)

print(f"Hasil Pengurutan (Besar ke Kecil): {data_terurut}")
