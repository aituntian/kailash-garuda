# USER — 用户情绪档案

## 基本信息

name: ""
timezone: "Asia/Shanghai"
daily_interventions: 0
last_reset: ""

## 情绪特征

# 稳定特征（累计5次同类模式后写入）
patterns: []

## Aha 触发词

personal_triggers:
  - "等等"
  - "原来如此"
  - "对！"
  - "我懂了"

## 已知情境映射

# 格式：条件 → 情绪解读
# 示例：凌晨2点心率高 → 写代码专注态，非焦虑
context_map: []

## 基线数据

resting_hr: 0        # 静息心率，首次使用后校准
stress_baseline: 0   # 压力基线
