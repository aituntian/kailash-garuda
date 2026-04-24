# Garuda 设备配置

生成时间: {{date}}

## 已选设备

| 模块 | 设备 | 接入方式 | 难度 |
|------|------|---------|------|
| 洞见之眼 | {{eye_device}} | {{eye_api}} | {{eye_difficulty}} |
| 觉察之爪 | {{claw_device}} | {{claw_api}} | {{claw_difficulty}} |
| 神谕之声 | {{voice_device}} | {{voice_api}} | {{voice_difficulty}} |
| 羽翼之色 | {{feather_device}} | {{feather_api}} | {{feather_difficulty}} |
| 蜕变印记 | {{memory_device}} | {{memory_api}} | {{memory_difficulty}} |

## BoBoClaw 配置

WebSocket endpoint: ws://bobo-claw.local:8080
LED pin: GPIO 48
NFC pin: GPIO 10

## 接入优先级

P0（必须）: 觉察之爪（手表心率）+ 羽翼之色（LED）
P1（加分）: 蜕变印记（极印 N1）+ 洞见之眼（大疆）
P2（概念）: 神谕之声（骨传导）
