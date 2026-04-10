import json

class MessageParser:
    """
    분산 노드 간에 교환되는 JSON 메시지의 유효성을 검증하고 
    파싱하는 상세 설계 모듈입니다.
    """
    
    @staticmethod
    def validate_ai_result(data: dict) -> bool:
        """AI_Result_Msg 규격 검증"""
        required_fields = ["person_detected", "confidence", "distance", "timestamp"]
        for field in required_fields:
            if field not in data:
                print(f"[Parser] Missing field in AI Result: {field}")
                return False
        
        # 신뢰도 범위 체크 (0.0 ~ 1.0)
        if not (0.0 <= data["confidence"] <= 1.0):
            print(f"[Parser] Invalid confidence value: {data['confidence']}")
            return False
            
        return True

    @staticmethod
    def validate_robot_command(data: dict) -> bool:
        """Robot_Command_Msg 규격 검증"""
        required_fields = ["speed", "steering", "e_stop"]
        for field in required_fields:
            if field not in data:
                print(f"[Parser] Missing field in Robot Command: {field}")
                return False
        
        # 회전각 범위 체크 (-1.0 ~ 1.0)
        if not (-1.0 <= data["steering"] <= 1.0):
            print(f"[Parser] Invalid steering value: {data['steering']}")
            return False
            
        return True

    @classmethod
    def parse(cls, raw_msg: bytes, msg_type: str):
        """바이트 데이터를 받아 디코딩 후 검증하여 반환"""
        try:
            data = json.loads(raw_msg.decode())
            
            if msg_type == "AI_RESULT":
                if cls.validate_ai_result(data):
                    return data
            elif msg_type == "COMMAND":
                if cls.validate_robot_command(data):
                    return data
            else:
                print(f"[Parser] Unknown message type: {msg_type}")
                
        except json.JSONDecodeError:
            print("[Parser] Failed to decode JSON message.")
        
        return None
