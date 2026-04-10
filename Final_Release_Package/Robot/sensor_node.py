import socket
import json
import time

def run_sensor_node(ip="127.0.0.1", port=5006):
    """
    센서 데이터를 주기적으로 TCP를 통해 전송하는 시뮬레이터입니다.
    """
    print(f"[Robot-Sensor] Node started. Attempting to connect to {ip}:{port}")
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    connected = False
    while not connected:
        try:
            sock.connect((ip, port))
            connected = True
            print("[Robot-Sensor] Connected to Main Server.")
        except ConnectionRefusedError:
            print("[Robot-Sensor] Server not ready, retrying in 2s...")
            time.sleep(2)

    try:
        while True:
            sensor_data = {
                "node_id": "sensor_01",
                "timestamp": time.time(),
                "data": {
                    "distance": round(1.5 + (time.time() % 1), 2),
                    "gyro_z": round(0.1 * (time.time() % 0.5), 3)
                }
            }
            
            message = json.dumps(sensor_data).encode()
            sock.sendall(message + b"\n")
            
            print(f"[Robot-Sensor] Sent: {sensor_data['data']}")
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("[Robot-Sensor] Sensor node stopped.")
    finally:
        sock.close()

if __name__ == "__main__":
    run_sensor_node()
