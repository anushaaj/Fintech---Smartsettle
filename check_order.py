from utils import CHANNELS

print("Channel iteration order:")
for cid in CHANNELS:
    print(f"  {cid}: {CHANNELS[cid]['name']}")
