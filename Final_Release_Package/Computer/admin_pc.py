import socket
import json
import time

def run_admin_pc(ip="127.0.0.1", port=5008):
    """
    관제 PC 및 관리자 모니터링 시뮬레이션 코드입니다.
    메인 서버로부터 시스템의 최종 상태를 수집하여 로그와 함께 출력합니다.
    """
    print(f"[Admin-PC] Monitoring Node started. Listening for Main Server...")
    
    # TCP 서버 소켓 설정
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(("0.0.0.0", port))
    sock.listen(1)
    
    try:
        while True:
            conn, addr = sock.accept()
            print(f"[Admin-PC] Connected to Main Server: {addr}")
            
            with conn:
                while True:
                    data = conn.recv(1024)
                    if not data: break
                    
                    try:
                        status = json.loads(data.decode())
                        print("\n" + "="*40)
                        print(f"  [DASHBOARD] Time: {time.strftime('%H:%M:%S')}")
                        print(f"  Status: {status.get('message', 'N/A')}")
                        print(f"  Robot Speed: {status.get('speed', 0.0)} m/s")
                        print(f"  Emergency: {'YES' if status.get('e_stop') else 'NO'}")
                        print("="*40)
                    except:
                        continue
                        
    except KeyboardInterrupt:
        print("[Admin-PC] Node stopped.")
    finally:
        sock.close()

if __name__ == "__main__":
    run_admin_pc()
