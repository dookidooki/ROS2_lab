import socket
import time
import struct

def run_udp_streamer(ip="127.0.0.1", port=5005):
    """
    가상의 카메라 프레임을 UDP 패킷으로 전송하는 시뮬레이터입니다.
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    print(f"[Robot-Cam] UDP Streamer started. Sending to {ip}:{port}")
    
    frame_id = 0
    try:
        while True:
            # 더미 프레임 생성 (프레임 번호 + 데이터)
            timestamp = time.time()
            frame_data = f"FRAME_DATA_{frame_id}".encode()
            
            # 헤더: [timestamp(d: 8bytes), frame_id(i: 4bytes)]
            header = struct.pack('di', timestamp, frame_id)
            message = header + frame_data
            
            sock.sendto(message, (ip, port))
            
            if frame_id % 30 == 0:
                print(f"[Robot-Cam] Sent Frame ID: {frame_id} at {timestamp}")
            
            frame_id += 1
            time.sleep(1/30) # 30 FPS 시뮬레이션
            
    except KeyboardInterrupt:
        print("[Robot-Cam] Streamer stopped.")
    finally:
        sock.close()

if __name__ == "__main__":
    run_udp_streamer()
