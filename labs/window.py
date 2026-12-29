"""第 18 周拓展。离线统计同一天、时间有序的模拟登录事件。"""
from collections import defaultdict, deque
from starter import read_events


def first_alerts(rows, threshold=3):
    """每个账号与设备组合仅保留第一次达到门槛的时刻，包括恰好相隔五分钟。"""
    history = defaultdict(deque)
    first = {}
    for row in rows:
        if row["result"] != "FAIL":
            continue
        key = row["user"], row["device"]
        hh, mm = map(int, row["time"].split(":"))
        minute = hh * 60 + mm
        recent = history[key]
        recent.append(minute)
        while minute - recent[0] > 5:
            recent.popleft()
        if len(recent) >= threshold:
            first.setdefault(key, row["time"])
    return first


if __name__ == "__main__":
    for threshold in [3, 4]:
        print("门槛", threshold, first_alerts(read_events(), threshold))
