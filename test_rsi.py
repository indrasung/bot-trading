import pandas as pd
from biquote import Biquote
import time

def main():
    print("=== TES PERBANDINGAN VOLUME DATA H1 vs H4 ===")
    bq = Biquote()
    
    sym = "EURUSD"
    
    print(f"\n1. Mengambil {sym} Timeframe H1 (limit 500)...")
    bars_h1 = bq.ohlc(sym, interval="1h", limit=500)
    if bars_h1:
        print(f"   >>> Hasil H1: Mendapatkan {len(bars_h1)} candle.")
        print(f"   >>> Setara dengan {len(bars_h1)/24:.1f} Hari data.")
        
    time.sleep(2)
    
    print(f"\n2. Mengambil {sym} Timeframe H4 (limit 500)...")
    bars_h4 = bq.ohlc(sym, interval="4h", limit=500)
    if bars_h4:
        print(f"   >>> Hasil H4: Mendapatkan {len(bars_h4)} candle.")
        print(f"   >>> Setara dengan {len(bars_h4)/6:.1f} Hari data.")

if __name__ == "__main__":
    main()
