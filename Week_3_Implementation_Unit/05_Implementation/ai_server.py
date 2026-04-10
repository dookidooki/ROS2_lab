import socket
import struct
import json
import sys
import os
import time

# 2주차 프로토콜 경로 추가
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'Week_2_Module_Protocol', '03_Protocol'))
from message_parser import MessageParser

def run_ai_server(udp_port=5005, tcp_host="127.0.0.1", tcp_dest_port=5007):
    """
    UDP 영상 데이터를 수신하여 프레임을 복원하고, 
    일정한 주기로 '사람 감지' 결과를 메인 서버로 전송하는 노드입니다.
    """
    # 1. UDP 수신 소켓 설정
    rx_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    rx_sock.bind(("0.0.0.0", udp_port))
    
    # 2. 메인 서버로 보낼 TCP 소켓 설정
    tx_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    print(f"[AI-Server] Node started. Waiting for Main Server at {tcp_dest_port}...")
    
    connected = False
    while not connected:
        try:
            tx_sock.connect((tcp_host, tcp_dest_port))
            connected = True
            print("[AI-Server] Connected to Main Server.")
        except ConnectionRefusedError:
            time.sleep(1)

    print("[AI-Server] Processing UDP Stream...")
    
    last_processed_frame = -1
    try:
        while True:
            data, addr = rx_sock.recvfrom(1024)
            
            # 1주차 설계에 따른 헤더 파싱 [timestamp(d), frame_id(i)]
            header_size = 12
            timestamp, frame_id = struct.unpack('di', data[:header_size])
            
            # 2주차 설계: 정렬 및 중복 방지 로직
            if frame_id <= last_processed_frame:
                continue # 오래된 패킷 무시
            
            last_processed_frame = frame_id
            
            # 사용자 요청: 일정 주기로 사람 감지 발생 (매 60프레임 = 약 2초)
            is_detected = (frame_id % 60 == 0)
            
            if is_detected:
                ai_result = {
                    "person_detected": True,
                    "confidence": 0.95,
                    "distance": round(1.2, 2),
                    "bbox": [100, 100, 50, 150],
                    "timestamp": time.time()
                }
                
                # 규격 검증 후 전송
                if MessageParser.validate_ai_result(ai_result):
                    tx_sock.sendall(json.dumps(ai_result).encode() + b"\n")
                    print(f"[AI-Server] Detected Person at Frame {frame_id}! Sent to Main Server.")

    except KeyboardInterrupt:
        print("[AI-Server] AI Server stopped.")
    finally:
        rx_sock.close()
        tx_sock.close()

if __name__ == "__main__":
    run_ai_server()
