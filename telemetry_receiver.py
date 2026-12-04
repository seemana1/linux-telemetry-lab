import json
import socket

HOST = "127.0.0.1"
PORT = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))
print(f"[RECEIVER] Listening for UDP sensor telemetry on {HOST}:{PORT}...")

try:
    while True:
        data, addr = sock.recvfrom(1024)
        packet = json.loads(data.decode("utf-8"))
        voltage = packet["voltage_V"]
        status = "ALERT: OVER-VOLTAGE" if voltage > 5.3 else "OK"
        print(
            f"Seq #{packet['seq']:03d} | Sensor: {packet['sensor_id']} | "
            f"V={voltage:.3f} V | Temp={packet['temp_C']:.1f} C | [{status}]"
        )
except KeyboardInterrupt:
    print("\n[RECEIVER] Shutting down cleanly.")
finally:
    sock.close()
