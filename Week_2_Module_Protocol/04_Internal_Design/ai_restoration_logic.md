# AI 영상 복원 및 정렬 로직 설계 (Week 2)

## 1. 개요
UDP(User Datagram Protocol)를 통해 수신된 카메라 데이터는 비연결성 특성상 패킷의 순서가 뒤섞이거나 유실될 수 있다. 본 노드는 이를 프레임 단위로 복원하여 분석 레이어로 전달하는 핵심 로직을 설계한다.

## 2. 복원 알고리즘 (Restoration Logic)

### 2.1 패킷 구조
- 전송부(Robot)에서 각 패킷 헤더에 `timestamp`와 `frame_id`를 삽입한다.

### 2.2 수신 및 정렬 (Jitter Buffer)
- 수신 측에서는 일정한 크기의 큐(Queue) 또는 버퍼를 유지한다.
- `frame_id`를 기준으로 오름차순 정렬하여 저장한다.

### 2.3 프레임 복원 및 유실 처리
1. **정상 상황:** `frame_id`가 연속적으로 들어올 경우 즉시 프레임 데이터를 결합하여 추론 모듈로 전달한다.
2. **역전 발생:** 현재 처리 중인 ID보다 낮은 ID를 가진 패킷이 나중에 도착하면 이를 폐기(Discard)한다.
3. **유실 발생:** 다음 ID가 일정 시간(Timeout) 내에 도착하지 않으면 해당 프레임을 건너뛰고 다음 프레임 처리를 준비한다.

## 3. 알고리즘 의사코드 (Pseudocode)
```python
buffer = {}
next_frame_to_process = 0

def on_receive(packet):
    header = parse_header(packet) # [timestamp, frame_id]
    buffer[header.frame_id] = packet.data
    
    # 순서대로 처리 시도
    while next_frame_to_process in buffer:
        process_frame(buffer.pop(next_frame_to_process))
        next_frame_to_process += 1
```

---
**비고:** 3주차 구현 시 위 로직을 실제 `ai_receiver.py` 모듈에 소켓 수신 핸들러와 함께 구현할 예정이다.
