import pandas as pd
from biquote import Biquote
import time

def main():
    print("=== TES BATAS AMAN BIQUOTE ===")
    bq = Biquote()
    
    # Kita uji 3 pair saja
    pairs_test = ["EURUSD", "GBPUSD", "USDJPY"]
    
    for sym in pairs_test:
        print(f"\nMencoba mengambil {sym} (limit 100)...")
        try:
            # LIMIT KITA TURUNKAN JADI 100
            bars = bq.ohlc(sym, interval="1h", limit=100) 
            
            if not bars:
                print(f">>> GAGAL: Data {sym} kosong (None/[]) <<<")
            else:
                print(f">>> BERHASIL: Mendapatkan {len(bars)} data untuk {sym} <<<")
                
        except Exception as e:
            print(f">>> ERROR FATAL: {e} <<<")
            
        # Beri jeda 3 detik sebelum lanjut ke pair berikutnya
        print("Menunggu 3 detik...")
        time.sleep(3)

if __name__ == "__main__":
    main()
