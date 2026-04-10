"""
Week 1: Networking Test - 테스트 코드
로봇 노드(Camera/Sensor)가 네트워크로 데이터를 송출하고 
수신 측에서 정상적으로 패킷을 받을 수 있는지 검증합니다.
"""

import unittest
import socket
import threading
import time
import struct
import json

class TestRobotNetworking(unittest.TestCase):
    def setUp(self):
        self.udp_ip = "127.0.0.1"
        self.udp_port = 5005
        self.tcp_ip = "127.0.0.1"
        self.tcp_port = 5006

    def test_udp_camera_reception(self):
        """UDP 카메라 패킷이 정상적으로 수신되는지 확인"""
        # 수신 소켓 생성
        rx_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        rx_sock.bind((self.udp_ip, self.udp_port))
        rx_sock.settimeout(2.0)
        
        print("\n[Test] Waiting for UDP Camera packet...")
        
        try:
            # 패킷 수신 대기 (최대 2초)
            data, addr = rx_sock.recvfrom(1024)
            
            # 수신 데이터 파싱 
            # Header: [timestamp(d), frame_id(i)] = 12 bytes
            header_size = 12
            timestamp, frame_id = struct.unpack('di', data[:header_size])
            frame_content = data[header_size:].decode()
            
            print(f"[Test] Received UDP Frame: ID={frame_id}, Content={frame_content}")
            
            # 검증
            self.assertGreaterEqual(frame_id, 0)
            self.assertTrue(frame_content.startswith("FRAME_DATA_"))
            
        except socket.timeout:
            self.fail("UDP Reception timed out. Streamer might not be running.")
        finally:
            rx_sock.close()

if __name__ == "__main__":
    # 이 테스트를 실행하기 전 udp_cam_streamer.py가 실행 중이어야 합니다.
    unittest.main()
