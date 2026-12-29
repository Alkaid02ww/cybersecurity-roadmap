"""第 10 周练习。只读取同目录里的虚构样本，无须安装第三方库。"""
import csv
from pathlib import Path


def read_events():
    with Path(__file__).with_name("events.csv").open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def summarize(rows):
    counts = {}
    unknown = 0
    for row in rows:
        # 在这里补全逻辑。仅统计 FAIL，缺失值或未识别的结果单列。
        # 先从 result = row.get("result") 开始。
        pass
    return counts, unknown


if __name__ == "__main__":
    print(summarize(read_events()))
