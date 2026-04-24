# 硬件五感系统

## 感官映射

| 感官 | 硬件 | Garuda 对应 | 核心能力 |
|------|------|------------|---------|
| 眼睛 | 大疆 Osmo Mobile 6 / AI 眼镜 | 洞见之眼 | 环境感知、Aha moment 截帧 |
| 耳朵 | 韶音 OpenRun Pro S810 | 神谕之声 | 私密骨传导，只有你能听到 |
| 体感 | 华为 Watch GT5 | 觉察之爪 | 心率、压力指数、血氧 |
| 表情 | 宝石角电子吧唧 | 羽翼之色 | 情绪外化，LED 颜色映射 |
| 记忆 | 极印 N1 | 蜕变印记 | 关键时刻实体化输出 |
| 神经末梢 | BoBoClaw ESP32-S3 | 神经系统 | 硬件执行网关（¥30 小智AI开发板）|
| 触发器 | NFC 贴纸 | 朝圣触碰 | 碰触弹出 AI 记忆页面 |

## 设备选择向导

首次配置时逐模块引导，选完后生成 `garuda-config.md`。

### 视觉感知（洞见之眼）
- 大疆 Osmo Mobile 6 — 推荐，稳定截帧，API 成熟
- Insta360 X4 — 全景，适合转山场景
- Meta Ray-Ban — 融入已有行为，最自然
- GoPro / 手机 — 备选

### 生理感知（觉察之爪）
- 华为 Watch GT5 — 推荐，心率+压力指数+血氧
- Apple Watch — iOS 生态首选
- Garmin — 户外场景（转山）首选
- Oura Ring — 睡眠数据更准
- 小米手环 — 入门选项

### 情绪外化（羽翼之色）
- 宝石角电子吧唧 — 推荐，可编程 LED，社交属性强
- Philips Hue / Govee — 空间氛围灯
- BoBoClaw ESP32 WS2812B — DIY，完全可控

### 私密反馈（神谕之声）
- 韶音 OpenRun Pro S810 — 推荐，骨传导私密性最佳
- AirPods Pro — iOS 生态
- 普通蓝牙耳机 — 备选

### 记忆输出（蜕变印记）
- 极印 N1 — 推荐，支持 NFC 芯片内嵌
- 富士 instax Link — 备选
- 普通打印机 — 无 NFC 功能

## BoBoClaw 接入

ESP32-S3 小智AI开发板作为硬件执行网关：
- WS2812B LED 驱动（情绪颜色）
- 音频输出（神谕之声备用）
- NFC 响应（朝圣触碰）
- 通过 WebSocket 接收 Garuda 指令
