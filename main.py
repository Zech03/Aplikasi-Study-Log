from datetime import datetime
import pytz

catatan = []
target_harian = 0  # Target durasi belajar per hari dalam menit
tz_jakarta = pytz.timezone('Asia/Jakarta')  # UTC+7

def cek_alarm_target():
    """Fungsi untuk mengecek status target dan memberikan alarm jika belum tercapai"""
    if target_harian == 0:
        return  # Tidak ada alarm jika target belum diset
    
    # Menghitung total waktu belajar
    total = sum(data['durasi'] for data in catatan)
    
    # Cek jam saat ini dengan timezone UTC+7 (Jakarta)
    waktu_sekarang = datetime.now(tz_jakarta)
    jam_sekarang = waktu_sekarang.hour
    tanggal_waktu = waktu_sekarang.strftime("%Y-%m-%d %H:%M:%S")
    
    if total >= target_harian:
        # Target sudah tercapai
        print("\n" + "="*50)
        print("🎉 ALARM: TARGET HARIAN TERCAPAI!")
        print("="*50)
        print(f"Waktu: {tanggal_waktu} (UTC+7)")
        print(f"Total waktu: {total} menit (Target: {target_harian} menit)")
        print(f"Selamat! Anda sudah mencapai target belajar hari ini! 🏆\n")
    else:
        # Target belum tercapai
        sisa = target_harian - total
        persentase = (total / target_harian) * 100
        
        print("\n" + "="*50)
        print("⚠️  ALARM: TARGET BELUM TERCAPAI")
        print("="*50)
        print(f"Waktu: {tanggal_waktu} (UTC+7)")
        print(f"Progress: {total}/{target_harian} menit ({persentase:.1f}%)")
        print(f"Sisa: {sisa} menit lagi untuk mencapai target")
        
        # Alert khusus jika sudah jam 20:00 ke atas (8 malam)
        if jam_sekarang >= 20:
            print("\n🔔 PERINGATAN MENJELANG AKHIR HARI!")
            print(f"Waktunya sangat terbatas! Segera belajar {sisa} menit lagi!\n")
        else:
            print(f"Masih ada waktu, segera tambah {sisa} menit lagi! 💪\n")

def tambah_catatan():
    print("\n--- Tambah Catatan Belajar ---")
    
    # Meminta input dari user
    mapel = input("Masukkan nama mapel: ")
    topik = input("Masukkan topik yang dipelajari: ")
    durasi = int(input("Masukkan durasi belajar (menit): "))
    
    # Mendapatkan waktu dengan timezone UTC+7
    waktu_sekarang = datetime.now(tz_jakarta)
    
    # Membuat dictionary untuk menyimpan satu catatan
    catatan_baru = {
        "mapel": mapel,
        "topik": topik,
        "durasi": durasi,
        "hari": waktu_sekarang.strftime("%A"),  # Nama hari (Senin, Selasa, dll)
        "tanggal": waktu_sekarang.strftime("%d"),  # Tanggal (01-31)
        "bulan": waktu_sekarang.strftime("%B"),  # Nama bulan (Januari, Februari, dll)
        "tahun": waktu_sekarang.strftime("%Y"),  # Tahun (2026)
        "waktu_lengkap": waktu_sekarang.strftime("%A, %d %B %Y %H:%M:%S")  # Format lengkap
    }
    
    # Menambahkan catatan ke dalam list
    catatan.append(catatan_baru)
    
    print(f"\n✓ Catatan berhasil ditambahkan!")
    print(f"📅 Waktu: {catatan_baru['waktu_lengkap']} (UTC+7)")
    
    # Otomatis cek alarm setelah menambah catatan
    if target_harian > 0:
        cek_alarm_target()

def lihat_catatan():
    print("\n--- Catatan Belajar ---")
    
    # Cek apakah ada data catatan
    if len(catatan) == 0:
        print("Belum ada catatan belajar. Mulai tambahkan catatan Anda!")
        return
    
    # Menampilkan semua catatan dengan nomor
    for i, data in enumerate(catatan, 1):
        print(f"\n{i}. Mapel: {data['mapel']}")
        print(f"   Topik: {data['topik']}")
        print(f"   Durasi: {data['durasi']} menit")
        print(f"   📅 Tanggal: {data['hari']}, {data['tanggal']} {data['bulan']} {data['tahun']}")
        print(f"   🕐 Waktu Lengkap: {data['waktu_lengkap']} (UTC+7)")

def total_waktu():
    print("\n--- Total Waktu Belajar ---")
    
    # Cek apakah ada data catatan
    if len(catatan) == 0:
        print("Belum ada catatan belajar.")
        return
    
    # Menghitung total durasi dengan loop
    total = 0
    for data in catatan:
        total += data['durasi']
    
    # Konversi menit ke jam dan menit
    jam = total // 60
    menit = total % 60
    
    print(f"Total waktu belajar: {total} menit")
    print(f"Atau: {jam} jam {menit} menit")

def set_target_harian():
    global target_harian
    print("\n--- Set Target Harian ---")
    
    target = int(input("Masukkan target durasi belajar per hari (menit): "))
    
    if target > 0:
        target_harian = target
        print(f"✓ Target harian berhasil diset: {target} menit")
    else:
        print("Target harus lebih besar dari 0!")

def cek_progress_harian():
    print("\n--- Progress Harian ---")
    
    if target_harian == 0:
        print("Target harian belum diset. Silakan set target terlebih dahulu!")
        return
    
    if len(catatan) == 0:
        print("Belum ada catatan belajar hari ini.")
        print(f"Target: {target_harian} menit")
        print(f"Progress: 0 menit (0%)")
        return
    
    # Menghitung total durasi
    total = sum(data['durasi'] for data in catatan)
    
    # Menghitung persentase progress
    persentase = (total / target_harian) * 100
    
    print(f"Target: {target_harian} menit")
    print(f"Progress: {total} menit ({persentase:.1f}%)")
    
    if total >= target_harian:
        print("🎉 Selamat! Target harian sudah tercapai!")
    else:
        sisa = target_harian - total
        print(f"⏱️  Masih kurang {sisa} menit lagi untuk mencapai target.")

def ringkasan_mingguan_per_mapel():
    print("\n--- Ringkasan Mingguan Per Mapel ---")
    
    if len(catatan) == 0:
        print("Belum ada catatan belajar. Mulai tambahkan catatan Anda!")
        return
    
    # Mengelompokkan catatan berdasarkan mapel
    ringkasan = {}
    for data in catatan:
        mapel = data['mapel']
        if mapel not in ringkasan:
            ringkasan[mapel] = 0
        ringkasan[mapel] += data['durasi']
    
    # Menampilkan ringkasan per mapel
    print("\nDurasi belajar per mapel (menit):")
    for mapel, total_durasi in ringkasan.items():
        jam = total_durasi // 60
        menit = total_durasi % 60
        print(f"\n📚 {mapel}")
        print(f"   Total: {total_durasi} menit ({jam}j {menit}m)")
    
    # Menampilkan mapel dengan durasi tertinggi
    mapel_terbanyak = max(ringkasan, key=ringkasan.get)
    durasi_terbanyak = ringkasan[mapel_terbanyak]
    print(f"\n⭐ Mapel paling banyak dipelajari: {mapel_terbanyak} ({durasi_terbanyak} menit)")

def menu():
    print("\n=== Study Log App ===")
    print("1. Tambah catatan belajar")
    print("2. Lihat catatan belajar")
    print("3. Total waktu belajar")
    print("4. Set target harian")
    print("5. Cek progress harian")
    print("6. Ringkasan mingguan per mapel")
    print("7. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        set_target_harian()
    elif pilihan == "5":
        cek_progress_harian()
    elif pilihan == "6":
        ringkasan_mingguan_per_mapel()
    elif pilihan == "7":
        print("Terima kasih, terus semangat belajar!")
        break
    else:
        print("Pilihan tidak valid")