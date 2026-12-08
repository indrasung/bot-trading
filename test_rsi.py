from biquote import Biquote

def main():
    print("=== TES KONEKSI BIQUOTE ===")
    bq = Biquote()
    
    print("Mencoba mengambil data EURUSD H1 (limit 5)...")
    try:
        bars = bq.ohlc("EURUSD", interval="1h", limit=5)
        print("\nHASIL DARI BIQUOTE:")
        print(bars)
        
        if not bars:
            print("\n>>> KESIMPULAN: BIQUOTE MENGEMBALIKAN DATA KOSONG (KONEKSI DIBLOKIR ATAU SERVER DOWN) <<<")
        else:
            print("\n>>> KESIMPULAN: BIQUOTE NORMAL, DATA BERHASIL DIAMBIL <<<")
            
    except Exception as e:
        print(f"\n>>> ERROR FATAL: {e} <<<")

if __name__ == "__main__":
    main()
