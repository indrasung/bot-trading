import pandas as pd
from biquote import Biquote
import time

PAIRS = [
    "EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "NZDUSD", "USDCHF", 
    "EURGBP", "GBPJPY", "EURJPY", "NZDCHF", "NZDJPY", "EURCHF", "GBPCHF", 
    "AUDCAD", "EURCAD", "GBPCAD", "XAUUSD", "BTCUSD"
]

def main():
    print("=== TES STRESS 19 PAIRS (LIMIT 500, JEDA 2 DETIK) ===")
    bq = Biquote()
    
    berhasil = 0
    gagal = 0
    start_time = time.time()
    
    for i, sym in enumerate(PAIRS):
        print(f"[{i+1}/19] Mengambil {sym}...", end=" ")
        try:
            bars = bq.ohlc(sym, interval="1h", limit=500)
            if not bars:
                print("❌ GAGAL (Kosong)")
                gagal += 1
            else:
                print(f"✅ SUKSES ({len(bars)} data)")
                berhasil += 1
        except Exception as e:
            print(f"❌ ERROR: {e}")
            gagal += 1
            
        # Jeda 2 detik antar pair
        time.sleep(2)
        
    end_time = time.time()
    
    print("\n=== HASIL AKHIR ===")
    print(f"Total Berhasil: {berhasil} pair")
    print(f"Total Gagal   : {gagal} pair")
    print(f"Total Waktu   : {end_time - start_time:.1f} detik")

if __name__ == "__main__":
    main()
