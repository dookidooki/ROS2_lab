# 시스템 아키텍처 및 네트워크 설계 (Week 1)

## 1. 노드 구성도 (Node Diagram)

```text
[Robot Node] 
    |-- (UDP: Port 5005) --> [AI Server Node] (영상 분석)
    |-- (TCP: Port 5006) --> [Main Server Node] (전체 제어)

[AI Server Node]
    |-- (TCP: Port 5007) --> [Main Server Node] (감지 결과 전송)

[Main Server Node]
    |-- (TCP: Port 5008) --> [Admin/DB Node] (모니터링)
    |-- (TCP: Port 5009) --> [Robot Node] (구동 명령)
```

## 2. 통신 프로토콜 설계

### 2.1 영상 스트리밍 (Video Stream)
- 전송 방식: UDP (User Datagram Protocol)
- 데이터 포맷: `[Timestamp(8 bytes)] + [Frame Data(N bytes)]`
- 주석: 실시간성을 위해 패킷 유실을 허용함.

### 2.2 센서 및 제어 메시지 (Sensor & Command)
- 전송 방식: JSON over TCP/Socket
- 예시 데이터:
  ```json
  {
    "node_id": "sensor_01",
    "timestamp": 1712730000,
    "data": {
      "distance": 1.2,
      "gyro_z": 0.05
    }
  }
  ```

## 3. 검증 전략
- 1주차에서는 로봇 노드가 가상을 데이터를 생성하여 네트워크로 송출하는 기능이 정상적인지 확인한다.
- 특히 UDP의 경우, 패킷 크기가 MTU(대략 1500 bytes)를 초과할 경우의 분할 전송 여부 등에 대한 초기 고려를 포함한다.
