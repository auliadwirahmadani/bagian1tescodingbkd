teks = "abcd"

# 1. Mengubah string menjadi huruf besar
huruf_besar = teks.upper()

# 2. Mengubah string menjadi huruf kecil
huruf_kecil = huruf_besar.lower()

# 3. Menduplikasi setiap karakter
duplikasi = "".join(huruf * 2 for huruf in teks)

# 4. Membalikkan string
balik = teks[::-1]

print(f"Huruf besar  : {huruf_besar}")
print(f"Huruf kecil  : {huruf_kecil}")
print(f"Duplikasi    : {duplikasi}")
print(f"Balik string : {balik}")
