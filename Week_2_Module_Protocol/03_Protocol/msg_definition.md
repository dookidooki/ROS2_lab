# 상세 메시지 규격 정의 (Week 2)

본 문서는 분산 시스템 각 노드 간에 교환되는 데이터의 상세 필드와 데이터 타입을 정의한다.

## 1. AI 추론 결과 메시지 (AI_Result_Msg)
AI 서버에서 메인 서버로 전송되는 데이터 규격이다.

| 필드명 | 타입 | 설명 |
| :--- | :--- | :--- |
| `person_detected` | Boolean | 사람 감지 여부 |
| `confidence` | Float | 감지 신뢰도 (0.0 ~ 1.0) |
| `distance` | Float | 감지된 사람까지의 추정 거리 (m) |
| `bbox` | List[int] | 바운딩 박스 좌표 `[x, y, w, h]` |
| `timestamp` | Float | 분석이 수행된 시점의 Epoch Time |

## 2. 로봇 제어 명령 메시지 (Robot_Command_Msg)
메인 서버에서 로봇 노드로 하달되는 구동 명령 데이터 규격이다.

| 필드명 | 타입 | 설명 |
| :--- | :--- | :--- |
| `speed` | Float | 전진/후진 속도 (m/s) |
| `steering` | Float | 회전 각도 (rad, -1.0 ~ 1.0) |
| `e_stop` | Boolean | 긴급 정지 활성화 여부 |
| `command_id` | Integer | 명령 순차 번호 |

## 3. 센서 데이터 메시지 (Sensor_Msg)
로봇에서 각 서버로 전송되는 원시 데이터 규격이다.

| 필드명 | 타입 | 설명 |
| :--- | :--- | :--- |
| `lidar_dist` | Float | 전방 장애물 거리 (m) |
| `imu_gyro_z` | Float | Z축 회전 각속도 |
| `battery` | Integer | 배터리 잔량 (%) |

---
**비고:** 모든 메시지는 JSON 형식으로 직렬화되어 TCP 소켓을 통해 전송되며, 데이터 유효성은 `message_parser.py`를 통해 상위 애플리케이션에 전달되기 전 검증된다.
