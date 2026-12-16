## Ingestion

I pull historical BTCUSDT 1h klines from Binance's public `/api/v3/klines` endpoint. Each request returns up to 1000 candles, so I loop and move `startTime` forward past the last candle's open time.

- **Rate limit:** Each request costs 2 weight out of 6000/min. That's nowhere near the limit, so a short `time.sleep` between requests is enough. No concurrency.
- **Errors:** If a request fails or returns non-200, the script prints the traceback to stderr and exits with code 1. I'd rather it crash than silently skip a batch.
- **Scope:** While developing I only fetch the last 7 days. Change `START_MS` to get the full history.
- **Storage:** Raw klines stay in memory (`all_klines`) for now. Next step is saving them to Parquet as-is, so I never have to call the API again. I picked Parquet over CSV because it keeps column types and is smaller and faster to read.