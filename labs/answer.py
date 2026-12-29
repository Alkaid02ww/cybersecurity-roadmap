"""第 10 周参考答案。统计失败的行数，不判断账号是否异常。"""
from starter import read_events


def summarize(rows):
    counts = {}
    unknown = 0
    for row in rows:
        result = row.get("result")
        if result == "FAIL":
            user = row["user"]
            counts[user] = counts.get(user, 0) + 1
        elif result != "OK":
            unknown += 1
    return counts, unknown


if __name__ == "__main__":
    counts, unknown = summarize(read_events())
    print("各账号失败次数", sorted(counts.items()))
    print("失败总数", sum(counts.values()), "未知结果", unknown)
