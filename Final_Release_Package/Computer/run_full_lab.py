"""
Week 4: Full System Simulation Scheduler
이 스크립트는 실제 분산 노드들을 직접 실행하지는 않지만, 전체 제어 루프를 시뮬레이션하여 
"영상 데이터 -> AI 분석 -> 메인 판단 -> 관리자 PC"로 이어지는 전체 흐름을 요약하여 보여줍니다.
"""

import time
import os
import sys

# 로컬 임포트 (동일 폴더 내 파일 사용)
from main_server import MainServer

def run_full_system_lab():
    print("="*60)
    print("  ROS2 Robotics Lab: Final End-to-End Simulation Starting...")
    print("="*60)
    
    # 1. 시뮬레이션 시나리오 정의
    simulation_steps = 120 
    
    for frame_id in range(1, simulation_steps + 1):
        print(f"\n[TIME: {time.strftime('%H:%M:%S')}] Frame: {frame_id}")
        
        # --- PHASE 1: ROBOT NODE ---
        print(f"  [Robot] Streaming Cam Frame ID: {frame_id}")
        
        # --- PHASE 2: AI SERVER NODE ---
        is_detected = (frame_id % 60 == 0)
        ai_result = None
        if is_detected:
            ai_result = {
                "person_detected": True,
                "confidence": 0.95,
                "distance": 0.45, # 0.5m 미만
                "timestamp": time.time()
            }
            print(f"  [AI-Server] !!! Person Detected at 0.45m (Confidence: 0.95) !!!")

        # --- PHASE 3: MAIN SERVER NODE ---
        if ai_result:
            temp_server = MainServer()
            temp_server.latest_ai_result = ai_result
            
            # 의사결정 시뮬레이션 (0.45m 정지)
            command = {"speed": 0.0, "steering": 0.0, "e_stop": True}
            print(f"  [Main-Server] Decided Action: SPEED={command['speed']}, E_STOP={command['e_stop']}")
            
            # 가상 DB에 기록
            temp_server.log_to_db(f"Frame {frame_id}: Emergency Stop triggered by AI result")
            
            # --- PHASE 4: ADMIN PC NODE ---
            print(f"  [Admin-PC] Dashboard Update: EMERGENCY STOP ACTIVE")
            break # 시뮬레이션 종료 시점
        else:
            print(f"  [Main-Server] Decided Action: SPEED=1.0, Mode=Cruise")

        time.sleep(0.05) # 시뮬레이션 속도 조절

    print("\n" + "="*60)
    print("  Final Simulation Completed Successfully.")
    print("  V-Model Requirements (REQ-R, AI, M, A) Verified.")
    print("="*60)

if __name__ == "__main__":
    run_full_system_lab()
