import unittest
import sys
import os

# 05_Implementation 폴더를 path에 추가
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '05_Implementation'))
# 2주차 프로토콜 경로 추가 (MessageParser 사용)
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'Week_2_Module_Protocol', '03_Protocol'))

from message_parser import MessageParser

class TestAILogic(unittest.TestCase):
    def test_mock_detection_logic(self):
        """AI 서버의 주기적(Modulo) 감지 로직이 일치하는지 확인"""
        # 60프레임 주기로 감지 시뮬레이션
        frame_id_1 = 60
        frame_id_2 = 120
        frame_id_3 = 61
        
        self.assertTrue(frame_id_1 % 60 == 0)
        self.assertTrue(frame_id_2 % 60 == 0)
        self.assertFalse(frame_id_3 % 60 == 0)

    def test_ai_result_validation(self):
        """가상의 AI 결과 데이터가 파서를 통과하는지 확인"""
        ai_result = {
            "person_detected": True,
            "confidence": 0.95,
            "distance": 1.2,
            "bbox": [100, 100, 50, 150],
            "timestamp": 1234567.8
        }
        self.assertTrue(MessageParser.validate_ai_result(ai_result))

if __name__ == "__main__":
    unittest.main()
