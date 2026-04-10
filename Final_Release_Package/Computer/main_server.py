import socket
import json
import time
import sys
import os
import threading

# 동일 폴더 내 message_parser 사용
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
        
        self.admin_conn = None
        self.robot_conn = None

    def log_to_db(self, message):
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"[{timestamp}] {message}\n"
        with open(self.db_log_file, "a", encoding="utf-8") as f:
            f.write(log_entry)

    def handle_ai_data(self):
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
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind(("0.0.0.0", self.port_sensor))
        sock.listen(1)
        print(f"[Main-Server] Sensor Listener started on port {self.port_sensor}")
        
        conn, addr = sock.accept()
        with conn:
            while True:
                data = conn.recv(1024)
                if not data: break
                
                try:
                    self.latest_sensor_data = json.loads(data.decode())
                    self.log_to_db(f"Sensor Data Received: {self.latest_sensor_data['data']}")
                except: continue

    def decide_and_control(self):
        if not self.latest_ai_result: return
        
        person_detected = self.latest_ai_result.get("person_detected", False)
        distance = self.latest_ai_result.get("distance", 10.0)
        confidence = self.latest_ai_result.get("confidence", 0.0)
        
        command = {
            "speed": 1.0,
            "steering": 0.0,
            "e_stop": False,
            "command_id": int(time.time())
        }
        
        if person_detected and distance < 0.5 and confidence > 0.8:
            command["speed"] = 0.0
            command["e_stop"] = True
            log_msg = "CRITICAL: Person Detected within 0.5m! E-STOP Triggered."
        elif person_detected and distance < 1.0:
            command["speed"] = 0.5
            log_msg = "WARNING: Person nearby. Slowing down to 0.5m/s."
        else:
            log_msg = "STATUS: Clear Path. Moving at cruise speed."

        if MessageParser.validate_robot_command(command):
            self.log_to_db(log_msg)
            print(f"[Main-Server] Decision: {log_msg}")

    def run(self):
        threading.Thread(target=self.handle_ai_data, daemon=True).start()
        threading.Thread(target=self.handle_sensor_data, daemon=True).start()
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("[Main-Server] Shutting down.")

if __name__ == "__main__":
    server = MainServer()
    server.run()
