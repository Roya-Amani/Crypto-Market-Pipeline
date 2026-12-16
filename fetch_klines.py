import requests
import time
import traceback
import sys
# import pandas as pd

URL="https://api.binance.com/api/v3/klines"
SYMBOL="BTCUSDT"
INTERVAL="1h"
LIMIT=1000
start_ms=1796797909000

try:
    all_klines=[]
    current_start=start_ms
    batch_num=0

    while True:
        batch_num+=1
        params={
            "symbol":SYMBOL,
            "interval":INTERVAL,
            "startTime":current_start,
            "limit":LIMIT
        }
        resp=requests.get(URL, params, timeout=10)
        batch=resp.json()

        if not batch:
            print('Empty')
            break       
        
        all_klines.extend(batch)

        if len(batch)<LIMIT:
            print('Finished')
            break
            
        last_open_time = batch[-1][0]
        current_start=last_open_time+3600000
        time.sleep(0.1)
    

    print(f'Total: {len(all_klines)} Candles.')
    
except Exception as e:
    print(f'Error Occured: {type(e).__name__}:{e}')
    print('Details:')
    traceback.print_exc()
    sys.exit(1)

finally:
    print('Done.')

# df=pd.DataFrame(all_klines)
# print(df)