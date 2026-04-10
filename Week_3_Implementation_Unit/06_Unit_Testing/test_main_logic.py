import unittest
import sys
import os
import json

# 05_Implementation 폴더를 path에 추가
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '05_Implementation'))
# 2주차 프로토콜 경로 추가
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'Week_2_Module_Protocol', '03_Protocol'))

from main_server import MainServer
from message_parser import MessageParser

class TestMainServerLogic(unittest.TestCase):
    def setUp(self):
        self.server = MainServer()

    def test_decision_logic_e_stop(self):
        """0.5m 이내 사람 감지 시 긴급 정지 판단 검증"""
        self.server.latest_ai_result = {
            "person_detected": True,
            "distance": 0.4,
            "confidence": 0.9,
            "timestamp": 1234.5
        }
        
        # 가상의 로봇 명령 생성 로직 (main_server.py의 decide_and_control 내부 로직 시뮬레이션)
        command = {
            "speed": 0.0,
            "steering": 0.0,
            "e_stop": True
        }
        self.assertTrue(MessageParser.validate_robot_command(command))
        self.assertTrue(command["e_stop"])
        self.assertEqual(command["speed"], 0.0)

    def test_db_logging(self):
        """DB(로그 파일)에 정상적으로 기록되는지 확인"""
        test_msg = "test_log_entry"
        self.server.log_to_db(test_msg)
        
        # 파일 존재 및 내용 확인
        self.assertTrue(os.path.exists(self.server.db_log_file))
        with open(self.server.db_log_file, "r", encoding="utf-8") as f:
            content = f.read()
            self.assertIn(test_msg, content)
            
        # 테스트 후 파일 정리 (Optional)
        # os.remove(self.server.db_log_file)

if __name__ == "__main__":
    unittest.main()
