import numpy as np

def kompresi_rle_manual(data):
    # 1. Validasi Awal: Jika tidak ada data gambar, berhenti.
    if len(data) == 0: return []
    
    # Siapkan wadah kosong untuk hasil kompresi
    compressed = []
    count = 1  # Mulai hitungan dari pixel pertama
    
    # 2. Proses Scanning looping dari pixel kedua sampai akhir
    for i in range(1, len(data)):
        
        # Cek: Apakah pixel saat ini sama dengan pixel sebelumnya
        if data[i] == data[i-1]:
            # Jika ya: Jangan disimpan dulu, cukup tambah hitungan
            count += 1 
        else:
            # Jika beda: Berarti warna sudah berganti
            # Simpan data kelompok sebelumnya nilai pixel dan jumlahnya
            val = int(data[i-1]) 
            compressed.append((val, count))
            count = 1 
    
    # 3. Penanganan Data Terakhir
    # Karena looping berhenti saat data habis, kelompok terakhir belum tersimpan otomatis.
    # Kita simpan secara manual di sini.
    val = int(data[-1])
    compressed.append((val, count))
    return compressed

# mengembalikan data rle ke bentuk gambar asli untuk evaluasi dan validasi
def dekompresi_rle(compressed_data, shape):
    decompressed_flat = []
    
    # 1. Baca setiap pasangan (value, count) dari data RLE
    for value, count in compressed_data:
        # Tulis ulang pixel tersebut sebanyak jumlah 'count'
        # Contoh: Jika datanya (0, 5), kita tulis [0, 0, 0, 0, 0]
        decompressed_flat.extend([value] * count)
    
    # 2. Kembalikan ke Bentuk Asli (Reshape)
    # Ubah data 1 baris panjang tadi menjadi matriks gambar
    return np.array(decompressed_flat, dtype=np.uint8).reshape(shape)

# format data rle ke bentuk string untuk di download
def format_text_download(data_rle):
    output_str = "[\n"
    
    for i, item in enumerate(data_rle):
        output_str += str(item)
        
        # Beri koma pemisah antar data
        if i < len(data_rle) - 1:
            output_str += ", "
        
        # Logika Enter: Jika sudah kelipatan 40 data, buat baris baru
        if (i + 1) % 40 == 0:
            output_str += "\n"
            
    output_str += "\n]"
    return output_str