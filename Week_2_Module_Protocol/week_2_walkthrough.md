# 2주차 작업 완료: 모듈 규격 및 상세 설계 (V-모델)

**ROS2 Robotics Lab** 프로젝트의 중간 설계 단계인 모듈 간 메시지 규격 정의와 서버 내부 로직 설계를 완료하였습니다. 사용자 요청대로 상세 필드(거리, 신뢰도, 회전 제어 등)가 모두 포함되었습니다.

## 작업 내용

### 1. 메시지 규격 정의 (Protocol)
각 노드 간에 교환되는 데이터의 구조와 타입을 확정하고, 이를 검증하는 파서를 구현하였습니다.
- [msg_definition.md](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_2_Module_Protocol/03_Protocol/msg_definition.md): AI 결과, 로봇 명령, 센서 데이터 상세 규격
- [message_parser.py](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_2_Module_Protocol/03_Protocol/message_parser.py): JSON 메시지 유효성 검증 모듈

### 2. 서버 내부 상세 설계 (Internal Design)
UDP 데이터 복원부터 AI 결과에 따른 의사결정까지의 상세 논리를 설계하였습니다.
- [ai_restoration_logic.md](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_2_Module_Protocol/04_Internal_Design/ai_restoration_logic.md): 지터 버퍼 및 프레임 정렬 알고리즘
- [main_server_logic.md](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_2_Module_Protocol/04_Internal_Design/main_server_logic.md): AI 신뢰도 및 센서 데이터를 활용한 제어 트리 설계

### 3. 주간 구현 계획 (Implementation Plan)
- [week_2_implementation.md](file:///c:/Users/bombt/Desktop/ROS2_Robotics_Lab/Week_2_Module_Protocol/week_2_implementation.md)

---

## 검증 방법

`message_parser.py`가 설계된 규격대로 필드를 검증하는지 확인하기 위해 직접 파일을 임포트하여 다음 테스트를 수행할 수 있습니다.

```python
from Week_2_Module_Protocol.03_Protocol.message_parser import MessageParser

# 정상 데이터 테스트
valid_data = b'{"person_detected": true, "confidence": 0.9, "distance": 1.5, "timestamp": 1234.5}'
result = MessageParser.parse(valid_data, "AI_RESULT")
print(result) # 정상 파싱됨

# 잘못된 데이터 테스트 (신뢰도 초과)
invalid_data = b'{"person_detected": true, "confidence": 1.5, "distance": 1.5, "timestamp": 1234.5}'
result = MessageParser.parse(invalid_data, "AI_RESULT")
print(result) # None 반환됨 (범위 오류)
```

## 다음 단계
2주차 과정이 성공적으로 마무리되었습니다. 이제 설계된 로직을 실제 코드로 옮기는 **3주차(노드 구현 및 단위 테스트)** 과정을 시작할까요? 
3주차에는 AI 서버의 수신기, 메인 서버의 컨트롤러 등 실제 동작하는 서버 노드들을 구현하게 됩니다.
