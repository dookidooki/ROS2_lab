import socket
import json
import time
import sys
import os
import threading

# 2주차 프로토콜 경로 추가
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'Week_2_Module_Protocol', '03_Protocol'))
from message_parser import MessageParser

class MainServer:
    def __init__(self, port_sensor=5006, port_ai=5007, port_admin=5008, port_robot_cmd=5009):
        self.port_sensor = port_sensor
        self.port_ai = port_ai
        self.port_admin = port_admin
        self.port_robot_cmd = port_robot_cmd
        
        self.db_log_file = "robot_db.log"
        self.latest_sensor_data = {}
        self.latest_ai_result = {}
        
        # 관리자 PC 및 로봇 구동기 연결 관리용 (간략화)
        self.admin_conn = None
        self.robot_conn = None

    def log_to_db(self, message):
        """가상 DB(로그 파일)에 데이터 기록"""
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"[{timestamp}] {message}\n"
        with open(self.db_log_file, "a", encoding="utf-8") as f:
            f.write(log_entry)

    def handle_ai_data(self):
        """AI 서버로부터 분석 결과를 수신하는 루프"""
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind(("0.0.0.0", self.port_ai))
        sock.listen(1)
        print(f"[Main-Server] AI Listener started on port {self.port_ai}")
        
        conn, addr = sock.accept()
        with conn:
            while True:
                data = conn.recv(1024)
                if not data: break
                
                parsed = MessageParser.parse(data, "AI_RESULT")
                if parsed:
                    self.latest_ai_result = parsed
                    self.decide_and_control()

    def handle_sensor_data(self):
        """로봇 노드로부터 센서 데이터를 수신하는 루프"""
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind(("0.0.0.0", self.port_sensor))
        sock.listen(1)
        print(f"[Main-Server] Sensor Listener started on port {self.port_sensor}")
        
        conn, addr = sock.accept()
        with conn:
            while True:
                data = conn.recv(1024)
                if not data: break
                
                # 센서 데이터 파싱 (단순화)
                try:
                    self.latest_sensor_data = json.loads(data.decode())
                    self.log_to_db(f"Sensor Data Received: {self.latest_sensor_data['data']}")
                except: continue

    def decide_and_control(self):
        """
        AI 및 센서 데이터를 바탕으로 의사결정 수행 (2주차 상세 설계 로직)
        """
        if not self.latest_ai_result: return
        
        person_detected = self.latest_ai_result.get("person_detected", False)
        distance = self.latest_ai_result.get("distance", 10.0)
        confidence = self.latest_ai_result.get("confidence", 0.0)
        
        # 제어 명령 초기화
        command = {
            "speed": 1.0,
            "steering": 0.0,
            "e_stop": False,
            "command_id": int(time.time())
        }
        
        # 1. 긴급 정지 판단
        if person_detected and distance < 0.5 and confidence > 0.8:
            command["speed"] = 0.0
            command["e_stop"] = True
            log_msg = "CRITICAL: Person Detected within 0.5m! E-STOP Triggered."
        elif person_detected and distance < 1.0:
            command["speed"] = 0.5
            log_msg = "WARNING: Person nearby. Slowing down to 0.5m/s."
        else:
            log_msg = "STATUS: Clear Path. Moving at cruise speed."

        # 규격 검증 및 로그 기록
        if MessageParser.validate_robot_command(command):
            self.log_to_db(log_msg)
            print(f"[Main-Server] Decision: {log_msg}")
            
            # (실제 환경에서는 여기서 로봇 노드 및 Admin PC로 전송)
            # if self.robot_conn: self.robot_conn.sendall(json.dumps(command).encode())

    def run(self):
        """멀티스레딩으로 수신 루프 실행"""
        threading.Thread(target=self.handle_ai_data, daemon=True).start()
        threading.Thread(target=self.handle_sensor_data, daemon=True).start()
        
        # 메인 루프 유지
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("[Main-Server] Shutting down.")

if __name__ == "__main__":
    server = MainServer()
    server.run()
