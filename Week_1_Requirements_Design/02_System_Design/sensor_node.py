import socket
import json
import time

def run_sensor_node(ip="127.0.0.1", port=5006):
    """
    센서 데이터를 주기적으로 TCP를 통해 전송하는 시뮬레이터입니다.
    """
    print(f"[Robot-Sensor] Node started. Attempting to connect to {ip}:{port}")
    
    # TCP 소켓 생성
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # 서버 대기 및 재시도 로직 (시뮬레이션 편의성)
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
            # 더미 센서 데이터 생성
            sensor_data = {
                "node_id": "sensor_01",
                "timestamp": time.time(),
                "data": {
                    "distance": round(1.5 + (time.time() % 1), 2),
                    "gyro_z": round(0.1 * (time.time() % 0.5), 3)
                }
            }
            
            message = json.dumps(sensor_data).encode()
            sock.sendall(message + b"\n") # 구분자로 개행 추가
            
            print(f"[Robot-Sensor] Sent: {sensor_data['data']}")
            time.sleep(1) # 1Hz
            
    except KeyboardInterrupt:
        print("[Robot-Sensor] Sensor node stopped.")
    finally:
        sock.close()

if __name__ == "__main__":
    # 실제 서버가 없는 상태에서 단독 실행 시 에러 방지를 위해 간단한 리시버 대기 필요 가능
    run_sensor_node()
