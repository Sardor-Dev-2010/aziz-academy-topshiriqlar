from datetime import datetime, timedelta

start_dt = datetime.fromisoformat(input().strip())
ops = int(input().strip())
elapsed_ms = int(input().strip())

elapsed_s = elapsed_ms / 1000
finish_dt = start_dt + timedelta(milliseconds=elapsed_ms)
rate = ops / elapsed_s

print(f"start={start_dt.strftime('%Y-%m-%d %H:%M:%S')} finish={finish_dt.strftime('%Y-%m-%d %H:%M:%S')} rate={rate:.2f}")