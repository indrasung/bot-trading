import pandas as pd
import numpy as np
from biquote import Biquote

# Daftar 19 Pair
PAIRS = [
    "EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "NZDUSD", "USDCHF", 
    "EURGBP", "GBPJPY", "EURJPY", "NZDCHF", "NZDJPY", "EURCHF", "GBPCHF", 
    "AUDCAD", "EURCAD", "GBPCAD", "XAUUSD", "BTCUSD"
]

def hitung_atr(df, period=14):
    hl = df['High'] - df['Low']
    hc = np.abs(df['High'] - df['Close'].shift())
    lc = np.abs(df['Low'] - df['Close'].shift())
    tr = pd.concat([hl, hc, lc], axis=1).max(axis=1)
    return tr.rolling(window=period).mean()

def hitung_rsi_momentum(df):
    momentum = (df['Close'] / df['Close'].shift(1)) * 100
    delta = momentum.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(alpha=1/3, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1/3, adjust=False).mean()
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return rsi.iloc[-1]

def get_data_d1_synced(bq, symbol):
    try:
        bars = bq.ohlc(symbol, interval="1h", limit=2000) # Ambil data yang cukup
        if not bars: return None, None
        df = pd.DataFrame(bars)
        if 'isOpen' in df.columns: df = df[~df['isOpen']]
        
        df.rename(columns={'open':'Open', 'high':'High', 'low':'Low', 'close':'Close'}, inplace=True)
        df['openTime'] = pd.to_datetime(df['openTime'])
        df.set_index('openTime', inplace=True)
        
        # Geser ke GMT+2 (Server MT4)
        df.index = df.index.tz_localize(None) + pd.Timedelta(hours=2)
        
        # Rakit D1
        df_d1 = df.resample('1D').agg({
            'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last'
        }).dropna()
        return df_d1, str(df_d1.index[-1])
        except Exception as e:
        print(f"ERROR {symbol}: {e}")  # <--- TAMBAHKAN BARIS INI
        return None, None

def main():
    print("=== MULAI DIAGNOSTIK RSI & ATR 19 PAIRS ===")
    bq = Biquote()
    
    hasil_ekstrem = []
    
    for sym in PAIRS:
        df_d1, _ = get_data_d1_synced(bq, sym)
        if df_d1 is None or len(df_d1) < 20: 
            print(f"{sym:7} | Gagal ambil data")
            continue
            
        # Buang candle hari ini yang belum tutup
        df_closed = df_d1.iloc[:-1]
        tanggal = df_closed.index[-1].strftime("%d %b %Y")
        
        rsi_val = hitung_rsi_momentum(df_closed)
        df_closed['ATR'] = hitung_atr(df_closed, 14)
        atr_val = df_closed['ATR'].iloc[-1]
        rng = df_closed['High'].iloc[-1] - df_closed['Low'].iloc[-1]
        atr_mult = rng / atr_val if atr_val > 0 else 0
        
        status = ""
        if rsi_val < 30:
            status = "OVERSOLD 🟢"
            hasil_ekstrem.append(sym)
        elif rsi_val > 70:
            status = "OVERBOUGHT 🔴"
            hasil_ekstrem.append(sym)
            
        print(f"{sym:7} | Tgl: {tanggal} | RSI: {rsi_val:5.2f} {status:15} | Candle: {atr_mult:.2f} ATR")

    print("\n=== KESIMPULAN ===")
    if hasil_ekstrem:
        print(f"Ada {len(hasil_ekstrem)} pair yang RSI-nya EKSTREM (<30 atau >70): {', '.join(hasil_ekstrem)}")
        print("Jika bot tidak mengirim Watchlist, berarti ada bug di logika Jam bot.")
    else:
        print("TIDAK ADA pair yang RSI-nya ekstrem hari ini. Pasar memang sedang netral.")
        print("Jika ini terjadi selama 2 minggu, sangat wajar bot tidak berbunyi.")

if __name__ == "__main__":
    main()
