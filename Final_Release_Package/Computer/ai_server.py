import socket
import json
import time
from message_parser import MessageParser

class AIServer:
    """
    로봇으로부터 받은 영상을 분석하여 장애물/사람을 감지하는 AI 서버 노드입니다.
    """
    def __init__(self, port=5006):
        self.port = port
        self.parser = MessageParser()

    def detect_objects(self, frame_data):
        """가상의 AI 추론 로직 (사람 감지 시뮬레이션)"""
        # 실제 환경에서는 OpenCV/PyTorch 가 구동되는 영역
        return {
            "person_detected": True,
            "confidence": 0.98,
            "distance": 0.3,  # 30cm 이내
            "timestamp": time.time()
        }

    def run(self):
        print(f"[AI-Server] Perception Node active on port {self.port}")
        # UDP 수신부 생략 (시뮬레이션용 스켈레톤)
        pass

if __name__ == "__main__":
    server = AIServer()
    server.run()
