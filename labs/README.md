[学习首页](../README.md) · [第一周](../docs/first.md) · [周计划](../docs/plan.md) · [资源库](../docs/resources.md) · [练习](../labs/README.md) · [进阶](../docs/advanced.md) · [速查与模板](../docs/terms.md)

# 五个练习与参考答案

场景是一间虚构的读书社。所有样本均为教学编造，同一天、同一时区，账号用字母代替。每次先写自己的判断，再展开答案。图形界面和手算能完成大部分任务。

<a id="lab1"></a>

## 实验一 · 通知能信吗

一条消息说得很急，你有三分钟决定怎么办。对每条都写下“要我做什么、有什么证据、从哪里核验”。

| 消息 | 你看到的内容 |
|---|---|
| 甲 | “读书社管理员”要求十分钟内扫描随信二维码补交会费，否则永久停用账号。 |
| 乙 | 你刚在自己打开的官方应用操作过修改绑定。应用内出现相应通知，没有索取信息。 |
| 丙 | 熟人头像发来“我换手机号了，帮我把刚收到的登录验证码发过来”。 |

<details>
<summary>核对三个决定</summary>

甲先暂停，单独打开熟悉的官方入口查缴费记录，必要时用原通讯录联系负责人。紧迫感值得警惕，无法单凭文案确定发件人。乙和刚才的操作相符，可在同一应用确认变更详情。丙拒绝转发验证码，改用已知号码核实联系人。头像不能证明身份。拓展阅读 [天津市通信管理局 · 防范钓鱼邮件风险提示](https://tjca.miit.gov.cn/zwgk/wlaqgl/art/2023/art_971418a2e1b848b6aed26d41a557a3d2.html)。

</details>

<a id="lab2"></a>

## 实验二 · 网页哪里出问题

打开自己浏览器里的 [Example Domain](https://example.org/)，按 F12 或从菜单打开开发者工具，选“网络 / Network”后刷新。仅抄下第一个文档的请求方法、状态码和类型。系统不支持就用下表，示例记录和该网站实际返回相互独立。不要复制 Cookie、请求头或导出个人浏览记录。

| 编号 | 方法 | 路径 | 状态 |
|---|---|---|---|
| R1 | GET | /books | 200 |
| R2 | GET | /style.css | 304 |
| R3 | GET | /old-cover.png | 404 |
| R4 | GET | /members | 401 |
| R5 | GET | /staff | 403 |

哪一条可能让页面缺图？哪一条允许复用缓存？收到拒绝时可以直接判断账号被盗吗？对照 [MDN · HTTP 响应状态码](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Reference/Status)。

<details>
<summary>查看判断依据</summary>

R1 的请求成功。R2 表示条件请求中的资源没有变化，可以使用有效缓存。R3 没有拿到这张图片，可能是路径已变。R4 表示缺少有效身份凭据，R5 表示服务端拒绝处理。状态码只描述这次响应，无法独立确定账号归属或失窃情况。请求完全没有响应和收到 404 是两种现象。

</details>

<a id="lab3"></a>

## 实验三 · 同一份记录，三种数法

数据在 [events.csv](events.csv)。id 是事件编号，time 是当天时刻，user 是账号代号，device 是设备代号，result 有 OK 成功、FAIL 失败、UNKNOWN 未知三种值。只数 FAIL。空文件没有事件，空白物理行由 CSV 读取器跳过，已读入但缺失结果的记录计为未知。样本里每条失败记录都有账号。

### 第一步，先手算

先只看前六行数据，跳过表头。给每个账号画正字。请区分“有多少个失败账号”和“有多少条失败记录”。接着把全部 24 条各数一次。

### 第二步，运行第一段 Python

先看 [Python 官方 · 在 Windows 上使用 Python](https://docs.python.org/zh-cn/3/using/windows.html) 或在 [Python 官方下载页与安装入口](https://www.python.org/downloads/) 获取适用的 Python 3 正式版。把仓库 ZIP 完整解压，打开 labs 文件夹，再像第一周那样在此处打开终端。输入 `python --version`，应显示 Python 3 的版本。Windows 也可试 `py -3`，macOS 或 Linux 常用 `python3`，后续命令中统一替换开头的 python。

用记事本或 IDLE 新建 first.py，保存在 labs 里，选择纯文本，确保文件名没有多余的 .txt。输入以下五行，注意缩进。

```python
n = 0
for result in ["OK", "FAIL", "FAIL"]:
    if result == "FAIL":
        n = n + 1
print(n)
```

运行 `python first.py`，预期显示 2。第 2 行依次取出列表的值，第 3 行判断是否相等，第 4 行只有条件成立才加一。把第 5 行缩进到循环里试试，解释为什么会看到多个数字。

### 第三步，补全统计

打开 [starter.py](starter.py)，保留 read_events。把 summarize 中的 pass 换成自己的判断与计数。对每条记录，访问 row.get("result")，用字典按账号累加。遇到陌生结果记入 unknown。字典查不到账号时，可以用 counts.get(user, 0) 取默认值。

```text
python starter.py
python check.py
```

初始模板还没有统计实现，测试会显示 FAIL。这时先读 test_first_six 比较的是哪两个数字。修改后重试，直到七项都显示 ok。没有安装环境时可直接阅读代码并手算。

### 第四步，换一种方式核对

[compare_sql.py](compare_sql.py) 在内存中建表，不写数据库文件。运行 `python compare_sql.py`，对照下面的查询。先筛选记录，再按账号分组，每组各数一次。

```sql
SELECT user, COUNT(*) AS total
FROM events
WHERE result = 'FAIL'
GROUP BY user
ORDER BY user
```

<details>
<summary>参考答案、命令与排错</summary>

前六条中 A 失败 3 次，D 失败 1 次。全部记录中 A、B、C、D、E 分别失败 3、4、3、3、3 次。五个账号共 16 次失败，另有 7 次成功、1 次未知。查询 OK 时 A 为 4，C、D、E 各 1，B 不会出现在结果里。

对照 [answer.py](answer.py) 后运行以下两行，只验证参考实现。若要验收自己写的版本，请去掉 --answer。

```text
python answer.py
python check.py --answer
```

找不到脚本先确认终端位于 labs，且各个 .py 和 events.csv 在同一目录。缩进错误时用四个空格表示一层，不混用制表符。只在改逻辑后才失败时，检查是否把未知也算作失败，或每读一行都重新初始化了字典。

</details>

<a id="lab4"></a>

## 实验四 · 设计读书社的私密笔记

规则很短。私密笔记仅作者可读可删，其他成员即使已登录也无权查看。请在纸上画三行两列的表，三行分别是未登录者、作者、其他成员，两列是查看和删除。给每一格写一句理由。再写一条不含笔记正文的拒绝日志。

<details>
<summary>对照权限表和示例日志</summary>

| 角色 | 查看 | 删除 |
|---|---|---|
| 未登录者 | 拒绝，身份未验证 | 拒绝，身份未验证 |
| 作者 | 允许，归属一致 | 允许，归属一致 |
| 其他成员 | 拒绝，归属不同 | 拒绝，归属不同 |

服务端每次处理动作都应检查身份和资源归属。示例为 `09:30 event=R6 actor=U2 action=read object=N7 decision=deny reason=not_owner`。对象代号仍需限制访问和保留时间。不要记密码、会话令牌或原文。参考 [OWASP · Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) 和 [OWASP · Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)。

</details>

<a id="lab5"></a>

## 实验五 · 失败三次是否需要升级

沿用实验三的数据。对同一账号与同一设备，最近五分钟内出现至少三条 FAIL 时标记一次候选。**包括恰好相隔五分钟的记录**。成功或未知均不计入次数，也不清空窗口。每组只记第一次满足条件的时刻。

1. 用纸条遮住后面的数据。每遇到一条 FAIL，就向前找同组五分钟内的 FAIL，连本行一起数。
2. 对比三次与四次两个门槛。记录每组触发的时刻和证据编号。可用 `python window.py` 核对。
3. 仅做完前两步再看以下补充信息。按已知标签评估门槛，未知单列。

<details>
<summary>补充信息 · 只用于课堂评估的模拟复核标签</summary>

值班同事通过独立渠道核实，A 和 D 属正常活动，B 和 E 已确认为需要升级的事件，C 尚未联系到本人。标签由题目给出，不能从先前的登录结果直接推出。

</details>

<details>
<summary>核对时间线、误报和示例交接单</summary>

三次门槛下，A 于 09:04 触发（02、03、05），B 于 09:08（07、08、10），C 于 09:16（13、14、16），E 于 09:22（19、20、21）。D 共三次，但相邻间隔六分钟。四次门槛只剩 B 于 09:09（07、08、10、11）。

| 门槛 | 候选组 | 已确认且命中 | 正常却被标记 | 已确认但漏掉 | 候选中待核实 |
|---|---|---|---|---|---|
| 3 | 4 | B、E | A | 无 | C |
| 4 | 1 | B | 无 | E | 无 |

排除标签未知的 C，三次门槛的精确率为 2/3，召回率为 2/2。四次门槛的精确率为 1/1，召回率为 1/2。C 始终保持未知。这个样本太小，不能用来决定真实系统的报警阈值。

**交接单示例**　截至 09:25，B、E 已由独立核验确认需升级。E 在事件 19–21 后还有一次成功（22），应优先由值班负责人核实该次成功的归属并按既定流程处置。C 的 13、14、16 达到五分钟边界，17 结果未知。可能是正常输错，也可能存在未授权尝试。请账号支持人员通过原登记渠道联系，09:45 前回报。核对后记录影响范围、恢复状态和后续监测责任人。

试着把数据顺序打乱或让日期跨午夜，原有脚本的假设就失效。真实分析需先统一完整时间、时区、顺序与去重规则。

</details>
