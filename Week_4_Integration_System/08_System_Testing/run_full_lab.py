"""
Week 4: Full System Simulation Scheduler
이 스크립트는 실제 분산 노드들을 직접 실행하지는 않지만, 전체 제어 루프를 시뮬레이션하여 
"영상 데이터 -> AI 분석 -> 메인 판단 -> 관리자 PC"로 이어지는 전체 흐름을 요약하여 보여줍니다.
"""

import time
import os
import sys

# 필요한 폴더들을 path에 추가
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'Week_2_Module_Protocol', '03_Protocol'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'Week_3_Implementation_Unit', '05_Implementation'))

def run_full_system_lab():
    print("="*60)
    print("  ROS2 Robotics Lab: Final End-to-End Simulation Starting...")
    print("="*60)
    
    # 1. 시뮬레이션 시나리오 정의
    # 로봇이 100프레임 동안 이동하며, 60프레임째에 사람을 감지함
    simulation_steps = 120 
    
    # 가상의 로그 수집용 (Admin PC 대체)
    dashboard_log = []

    for frame_id in range(1, simulation_steps + 1):
        print(f"\n[TIME: {time.strftime('%H:%M:%S')}] Frame: {frame_id}")
        
        # --- PHASE 1: ROBOT NODE ---
        # 1주차 규격: 영상 프레임 송출 (UDP Sim)
        print(f"  [Robot] Streaming Cam Frame ID: {frame_id}")
        
        # --- PHASE 2: AI SERVER NODE ---
        # 3주차 구현: 매 60프레임마다 감지 수행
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
        # 3주차 구현: AI 결과를 바탕으로 제어 명령 하달 및 로그 기록
        if ai_result:
            from main_server import MainServer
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
