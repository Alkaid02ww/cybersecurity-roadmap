"""运行 python check.py 检查你的 starter.py，加 --answer 检查参考答案。"""
import sys
import unittest
from starter import read_events
from compare_sql import query
from window import first_alerts
if "--answer" in sys.argv:
    sys.argv.remove("--answer")
    from answer import summarize
else:
    from starter import summarize


class Check(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(summarize([]), ({}, 0))

    def test_unknown(self):
        self.assertEqual(summarize([{}, {"result":""}, {"result":"PENDING"}]), ({}, 3))

    def test_other_user(self):
        self.assertEqual(summarize([{"user":"Z", "result":"FAIL"},
                                    {"user":"Z", "result":"OK"}]), ({"Z":1}, 0))

    def test_first_six(self):
        self.assertEqual(summarize(read_events()[:6]), ({"A":3, "D":1}, 0))

    def test_full(self):
        rows = read_events()
        self.assertEqual(len(rows), 24)
        self.assertEqual(sum(row["result"] == "OK" for row in rows), 7)
        self.assertEqual(summarize(rows), ({"A":3,"B":4,"C":3,"D":3,"E":3}, 1))

    def test_sql(self):
        rows = read_events()
        self.assertEqual(dict(query(rows)), summarize(rows)[0])

    def test_time(self):
        self.assertEqual(first_alerts(read_events()), {
            ("A","PC1"):"09:04", ("B","PC2"):"09:08",
            ("C","PC3"):"09:16", ("E","PC5"):"09:22"})
        self.assertEqual(first_alerts(read_events(),4), {("B","PC2"):"09:09"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
