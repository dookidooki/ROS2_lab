# 최종 배포 패키지 구현 계획서 (Final Release Package)

본 패키지는 ROS2 로봇 지능형 제어 시스템의 V-모델 개발 과정을 통해 도출된 최종 산출물들을 실제 구동 환경(컴퓨터 및 로봇)에 맞게 정리한 것입니다. 특히 NVIDIA Jetson, Raspberry Pi와 같은 **엣지 디바이스(Edge Device)** 및 클라우드 환경에서 안정적으로 구동될 수 있도록 Docker 환경을 기본으로 제공합니다.

## 1. 시스템 구조 개요
전체 시스템은 로봇 노드에서 데이터를 송신하고, 서버에서 AI 분석 및 제어 결정을 내리는 분산 아키텍처를 따릅니다. Docker를 사용하여 하드웨어 의존성을 최소화하고 배포를 간소화하였습니다.

## 2. 구성 요소 상세

### 가. 컴퓨터 시스템 (Computer)
- **main_server.py**: 시스템의 핵심 제어 로직을 관리합니다.
- **ai_server.py**: Vision 기반 객체 감지 및 데이터 분석을 수행합니다.
- **admin_pc.py**: 실시간 시스템 상태 모니터링 및 로그 관리 대시보드입니다.
- **Dockerfile**: 64비트 아키텍처 환경에 최적화된 서비스 컨테이너 설정입니다.

### 나. 로봇 시스템 (Robot)
- **sensor_node.py**: 외부 센서 인터페이스 및 데이터 전송을 담당합니다.
- **udp_cam_streamer.py**: 고해상도 영상 스트리밍을 위한 UDP 통신 모듈입니다.
- **Dockerfile**: 엣지 디바이스의 하드웨어(GPU, GPIO, Camera) 접근 권한이 포함된 컨테이너 설정입니다.

### 다. 통합 관리 및 인프라
- **docker-compose.yml**: 모든 마이크로서비스(Computer & Robot)의 오케스트레이션을 담당합니다.
- **deploy.sh**: 환경 체크 및 자동 배포를 위한 쉘 스크립트입니다.
- **message_parser.py**: 데이터 무결성을 위한 표준 프로토콜 검증 모듈입니다.

## 3. 실행 방법

### 방법 1: 추천 통합 시스템 실행 (One-Click)
엣지 디바이스 또는 서버에서 터미널을 열고 다음 명령어를 실행합니다:
```bash
# 스크립트 실행 권한 부여
chmod +x deploy.sh

# 시스템 전체 배포 시작
./deploy.sh
```
*이 명령어는 Docker 이미지를 빌드하고, 컨테이너를 백그라운드에서 실행하며, 하드웨어 장치를 연결합니다.*

### 방법 2: 수동 실행 (Docker Compose)
```bash
docker-compose up --build
```

### 방법 3: 개발자 모드 (호스트 직접 실행)
1. Python 3.8 이상 설치
2. `python ./Computer/main_server.py`, `python ./Robot/sensor_node.py` 등을 개별 터미널에서 실행

## 4. 엣지 디바이스 설정 참고
- **하드웨어 가속**: NVIDIA Jetson 사용 시 `nvidia-container-runtime` 설치를 권장합니다.
- **장치 경로**: 기본으로 `/dev/video0` (카메라) 및 `/dev/ttyUSB0` (센서)를 사용하도록 설정되어 있습니다. 장치 연결 상태에 따라 `docker-compose.yml`을 수정하십시오.

## 5. 모니터링 및 로그
- **실시간 로그 확인**: `docker-compose logs -f`
- **로그 스토리지**: `logs/` 폴더 내에 통합 로그가 저장됩니다.
