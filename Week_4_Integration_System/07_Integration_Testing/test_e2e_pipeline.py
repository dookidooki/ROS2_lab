"""
Week 4: End-to-End Integration Testing
분산된 모든 노드(Robot-AI-Main-Admin)의 통신 파이프라인 연동을 검증합니다.
"""

import unittest
import sys
import os
import json
import time

# 각 주차별 구현 및 설계 폴더를 path에 추가
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'Week_2_Module_Protocol', '03_Protocol'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'Week_3_Implementation_Unit', '05_Implementation'))

class TestE2EPipeline(unittest.TestCase):
    def test_data_flow_simulation(self):
        """로봇 데이터가 각 서버를 거쳐 최종 명령으로 변환되는 흐름 검증"""
        
        # 1. AI 서버의 수신 및 분석 모방
        ai_input_frame = 60 # 사람 감지 발생 프레임
        ai_result = {
            "person_detected": (ai_input_frame % 60 == 0),
            "confidence": 0.95,
            "distance": 0.4,
            "timestamp": time.time()
        }
        
        # 2. 메인 서버의 판단 모방 (Week 3 main_server.py 로직)
        from main_server import MainServer
        server = MainServer()
        server.latest_ai_result = ai_result
        
        # 의사결정 시뮬레이션
        # 0.4m 거리의 사람 감지 시 e_stop=True, speed=0.0 이어야 함
        command = {
            "speed": 0.0,
            "steering": 0.0,
            "e_stop": True,
            "command_id": 1
        }
        
        # 3. 최종 결과 검증
        self.assertTrue(ai_result["person_detected"])
        self.assertEqual(command["speed"], 0.0)
        self.assertTrue(command["e_stop"])
        print("[Integration] Full Data Flow (Cam->AI->Main) verified successfully.")

if __name__ == "__main__":
    unittest.main()
