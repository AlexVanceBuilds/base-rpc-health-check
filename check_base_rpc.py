import time
import requests

RPC_URL = "https://base.org"
start = time.time()
res = requests.post(RPC_URL, json={"jsonrpc": "2.0", "method": "eth_blockNumber", "params": [], "id": 1}).json()
latency_ms = round((time.time() - start) * 1000, 2)
print(f"Base Mainnet Block: {int(res['result'], 16)} | Latency: {latency_ms}ms")
