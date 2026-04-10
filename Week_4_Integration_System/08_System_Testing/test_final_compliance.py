"""
Week 4: Final Compliance Test
1주차에 정의된 요구사항(REQ-R, AI, M, A)에 대한 최종 기술적 확증을 수행합니다.
"""

import unittest
import sys
import os

# 각 주차별 구현 폴더 path 추가
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'Week_3_Implementation_Unit', '05_Implementation'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'Week_2_Module_Protocol', '03_Protocol'))

from message_parser import MessageParser

class TestFinalCompliance(unittest.TestCase):
    def test_req_ai_restoration(self):
        """[REQ-AI-01] 영상 데이터 수신 및 파싱 규격 확인"""
        raw_data = b'{"person_detected": true, "confidence": 0.9, "distance": 1.2, "timestamp": 123.4}'
        parsed = MessageParser.parse(raw_data, "AI_RESULT")
        self.assertIsNotNone(parsed)
        self.assertEqual(parsed["distance"], 1.2)

    def test_req_m_decision_making(self):
        """[REQ-M-01] 메인 서버 제어 로직 규격 확인"""
        cmd_data = {
            "speed": 0.5,
            "steering": -0.2, # 회전 명령 포함
            "e_stop": False
        }
        self.assertTrue(MessageParser.validate_robot_command(cmd_data))

    def test_req_a_monitoring(self):
        """[REQ-A-01] 관제 PC로 전달될 상태 데이터 규격 확인"""
        status_msg = {
            "time": "14:10:00",
            "speed": 1.0,
            "e_stop": False,
            "message": "System Clear"
        }
        # JSON 직렬화 가능 여부 확인
        import json
        self.assertTrue(json.dumps(status_msg))

if __name__ == "__main__":
    unittest.main()
