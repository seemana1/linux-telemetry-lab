import json
import socket
import time
import numpy as np

TARGET_IP = "127.0.0.1"
TARGET_PORT = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
rng = np.random.default_rng(42)

print(f"[SENSOR NODE] Streaming 15 telemetry packets to {TARGET_IP}:{TARGET_PORT}...")
for seq in range(1, 16):
    voltage = 5.0 + float(rng.normal(0, 0.05))
    if seq == 10:
        voltage = 5.65

    payload = {
        "seq": seq,
        "sensor_id": "PSU-RAIL-01",
        "voltage_V": round(voltage, 4),
        "temp_C": round(38.5 + 0.1 * seq + float(rng.normal(0, 0.2)), 2),
    }
    sock.sendto(json.dumps(payload).encode("utf-8"), (TARGET_IP, TARGET_PORT))
    time.sleep(0.2)

print("[SENSOR NODE] Transmission complete.")
sock.close()
