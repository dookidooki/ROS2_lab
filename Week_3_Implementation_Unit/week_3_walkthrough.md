# 3주차 작업 완료: 노드 구현 및 단위 테스트 (V-모델)

**ROS2 Robotics Lab** 프로젝트의 핵심인 서버측 노드(AI, Main, Admin) 구현과 로직 검증을 완료하였습니다. 특히 사용자 요청에 따라 정기적인 AI 감지 시나리오와 DB(로그 파일) 저장 기능이 포함되었습니다.

## 작업 내용

### 1. 주요 노드 구현 (Implementation)
- [ai_server.py](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_3_Implementation_Unit/05_Implementation/ai_server.py): 
  - UDP 영상 패킷을 수신하여 매 60프레임마다 '사람 감지' 결과를 생성 및 전송합니다.
- [main_server.py](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_3_Implementation_Unit/05_Implementation/main_server.py): 
  - AI 분석 결과와 센서 데이터를 수집하여 속도/회전/긴급정지 여부를 결정합니다.
  - 모든 결정 사항을 `robot_db.log` 파일에 기록합니다.
- [admin_pc.py](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_3_Implementation_Unit/05_Implementation/admin_pc.py): 
  - 메인 서버로부터 데이터를 전달받아 콘솔 대시보드에 실시간 상태를 출력합니다.

### 2. 단위 테스트 (Unit Testing)
- [test_ai_logic.py](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_3_Implementation_Unit/06_Unit_Testing/test_ai_logic.py): AI 서버의 프레임 정렬 및 정기 감지 로직을 검증합니다.
- [test_main_logic.py](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_3_Implementation_Unit/06_Unit_Testing/test_main_logic.py): 메인 서버의 의사결정 브랜치와 DB 로그 기록 기능을 검증합니다.

### 3. 주간 구현 계획 (Implementation Plan)
- [week_3_implementation.md](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_3_Implementation_Unit/week_3_implementation.md)

---

## 검증 방법

3주차 작업은 개별 노드들의 '기능'을 확인하는 단계입니다. 서버 측 노드들을 개별적으로 실행해 볼 수 있습니다.

```powershell
# 예시: 메인 서버 실행 및 로그 기록 확인
python Week_3_Implementation_Unit\05_Implementation\main_server.py
```

## 다음 단계
3주차 과정이 성공적으로 마무리되었습니다. 이제 분산된 모든 노드(Robot, AI, Main, Admin)를 한 번에 연결하여 전체 시나리오를 검증하는 **4주차(전체 통합 및 시스템 테스트)** 단계만 남았습니다. 

4주차에는 실제 로봇 노드로부터 데이터가 흘러들어와 AI 서버를 거쳐 최종 구동 명령이 내려지는 전체 파이프라인을 확인하게 됩니다. 준비되셨다면 말씀해 주세요!
