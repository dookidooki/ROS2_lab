# 1주차 작업 완료: 분산 시스템 설계 및 통신 스켈레톤 (V-모델)

**ROS2 Robotics Lab** 프로젝트의 첫 단추인 시스템 설계와 노드 간 통신 기초를 완성하였습니다. 로봇-AI서버-메인서버-관제PC로 이어지는 분산 환경의 요구사항을 반영하였습니다.

## 작업 내용

### 1. 요구사항 분석 및 설계 (Requirements & Design)
전체 노드 간의 데이터 흐름(UDP/TCP)과 각 노드별 기능 요구사항을 정의하였습니다.
- [requirements.md](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_1_Requirements_Design/01_Requirements/requirements.md)
- [architecture.md](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_1_Requirements_Design/02_System_Design/architecture.md)

### 2. 작동 코드 (Working Code)
로봇 노드에서 데이터를 송출하는 핵심 시뮬레이터를 구현하였습니다.
- **UDP Camera Streamer:** 30FPS로 가상 프레임(Person 감지용)을 송출합니다.
  - [udp_cam_streamer.py](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_1_Requirements_Design/02_System_Design/udp_cam_streamer.py)
- **Sensor Node:** 1Hz 주기로 자이로 및 거리 데이터를 전송하는 스켈레톤입니다.
  - [sensor_node.py](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_1_Requirements_Design/02_System_Design/sensor_node.py)

### 3. 테스트 코드 (Test Code)
송출된 데이터가 네트워크 수신부에서 정상적으로 수신되는지 검증합니다.
- **Networking Test:** [test_networking.py](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_1_Requirements_Design/02_System_Design/test_networking.py)

---

## 검증 방법

본 코드는 분산 시스템이므로, 테스트를 위해 두 개의 터미널이 필요합니다.

```powershell
# 터미널 1: 테스트 코드 실행 (수신 대기)
python Week_1_Requirements_Design\02_System_Design\test_networking.py

# 터미널 2: 스트리머 실행 (송신 시작)
python Week_1_Requirements_Design\02_System_Design\udp_cam_streamer.py
```

## 다음 단계
1주차 과정이 성공적으로 마무리되었습니다. **2주차(모듈 규격 및 상세 설계)** 과정을 시작할까요? 
2주차에는 AI 서버의 영상 복원 로직과 메인 서버의 제어 인터페이스 설계에 집중하게 됩니다.
