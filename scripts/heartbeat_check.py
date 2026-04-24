#!/usr/bin/env python3
"""
Garuda heartbeat — 轮询手表数据，评估信号，判断是否介入。
用法: python3 heartbeat_check.py [--mock]
"""

import json
import sys
import argparse
from datetime import datetime

# 模拟数据（无真实手表时使用 --mock）
MOCK_DATA = {
    "heart_rate": 95,
    "stress_index": 72,
    "timestamp": datetime.now().isoformat()
}

BASELINES = {
    "resting_hr": 65,
    "stress_baseline": 40
}


def evaluate_signals(data: dict) -> dict:
    signals = []

    hr_delta = data["heart_rate"] - BASELINES["resting_hr"]
    if hr_delta > 15:
        signals.append("heart_rate_high")

    if data["stress_index"] > 70:
        signals.append("stress_high")

    hour = datetime.now().hour
    if 0 <= hour < 4:
        signals.append("time_anomaly")

    return {
        "signals": signals,
        "signal_count": len(signals),
        "should_intervene": len(signals) >= 2,
        "hr_delta": hr_delta,
        "data": data
    }


def get_snake_type(result: dict) -> str:
    signals = result["signals"]
    if "heart_rate_high" in signals and "time_anomaly" in signals:
        return "焦虑之蛇"
    if "heart_rate_high" in signals and "stress_high" in signals:
        return "执念之蛇"
    if "stress_high" in signals:
        return "内耗之蛇"
    return "unknown"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mock", action="store_true", help="使用模拟数据")
    parser.add_argument("--json", action="store_true", help="JSON 输出")
    args = parser.parse_args()

    data = MOCK_DATA if args.mock else fetch_watch_data()
    result = evaluate_signals(data)

    if result["should_intervene"]:
        result["snake_type"] = get_snake_type(result)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"心率: {data['heart_rate']} bpm (基线+{result['hr_delta']})")
        print(f"压力: {data['stress_index']}")
        print(f"信号数: {result['signal_count']} — {'需介入' if result['should_intervene'] else '静默观察'}")
        if result["should_intervene"]:
            print(f"情绪之蛇: {result.get('snake_type', 'unknown')}")


def fetch_watch_data() -> dict:
    # TODO: 接入华为 Watch GT5 / Apple Watch / Garmin API
    # 华为健康 API: https://developer.huawei.com/consumer/cn/hms/huawei-healthkit/
    raise NotImplementedError("请使用 --mock 或实现真实手表接入")


if __name__ == "__main__":
    main()
