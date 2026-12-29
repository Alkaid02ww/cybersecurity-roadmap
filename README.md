# cybersecurity-roadmap-zh · 网络安全学习路线图（中文版）

第一次打开终端也能跟着做。用 24 周学会读懂一次网页请求、判断一条告警、设计一组权限，再完成一份能让别人复核的安全作品。后续沿五个方向继续深入。

**[打开交互学习页](https://alkaid02ww.github.io/cybersecurity-roadmap-zh/)**　·　[下载完整学习包](https://github.com/Alkaid02ww/cybersecurity-roadmap-zh/archive/refs/heads/main.zip)　·　[第一周每天做什么](docs/first.md)　·　[精选课程与练习平台](docs/resources.md)

## 今天只做一件事

在桌面建一个 `net-study` 文件夹，在里面建 `notes`。用记事本保存一句话到 `notes/day1.txt`。关掉记事本，重新找到它。能解释文件名、后缀和上级目录，今天就过关了。接着按[七天日程](docs/first.md)学会用两条命令找文件。第一周不用写代码、买课或租服务器。

## 怎么用这份路线

每周按 **5 小时**设计，6 个月约 120 小时。每周少于 3 小时就把一周拆成两周。第一轮只挑一门主课，实际做出成果再换主题。主线覆盖个人防护、网络、编程、安全开发与防守分析。专家能力要靠长期项目和反馈积累。

| 周数 | 学什么 | 可以交出的作品 |
|---|---|---|
| [第 1–4 周](docs/plan.md#w1) | 电脑与账号 | 文件树、恢复记录和可疑消息判断 |
| [第 5–8 周](docs/plan.md#w5) | 网络与网页 | 网页请求流程图和三行观察表 |
| [第 9–12 周](docs/plan.md#w9) | 编程与数据 | 一份可重复运行的日志统计，含 SQL 复核 |
| [第 13–16 周](docs/plan.md#w13) | 权限与软件安全 | 访问权限表、数据流图和日志字段规范 |
| [第 17–20 周](docs/plan.md#w17) | 安全运营与响应 | 带证据编号的时间线、告警评估和交接单 |
| [第 21–24 周](docs/plan.md#w21) | 专项作品与复盘 | 一份经三个反例复查的专项作品 |

## 第一轮只开这几门

| 我现在想学 | 首选 | 看完做什么 |
|---|---|---|
| 电脑为什么能运行程序 | [计算机科学速成课 · CrashCourse字幕组](https://www.bilibili.com/video/BV1EW411u7th/?p=18)，先看 P18 | 关掉程序，再找已保存的文件 |
| 如何保护账号 | [哈佛 CS50 网络安全 · 中英字幕版](https://www.bilibili.com/video/BV1wJy3BLEe7/) 或 [Cisco Networking Academy · 网络安全简介](https://www.netacad.com/zh/courses/introduction-to-cybersecurity?courseLang=zh-CN) | 独立完成[三条模拟通知](labs/README.md#lab1) |
| 怎么用终端 | [Linux 零基础 · 黑马程序员](https://www.bilibili.com/video/BV1n84y1i7td/?p=11)，先看 P11–16 | 在 [蓝桥云课 · Linux 基础入门](https://www.lanqiao.cn/courses/1) 练习看目录 |
| 浏览器怎样拿到网页 | [计算机网络微课堂 · 湖科大教书匠](https://www.bilibili.com/video/BV1c4411d7jb/?p=7)，先看 P7–9、58–59、70、73 | 完成[网页观察](labs/README.md#lab2) |
| 怎样处理安全日志 | [Python 零基础 · 黑马程序员](https://www.bilibili.com/video/BV1qW4y1a7fU/)，从变量、判断和循环开始 | 用[随附样本](labs/events.csv)先数一遍再写程序 |

## 继续学习

- [24 周逐周任务单](docs/plan.md)每周包括问题、学习、练习和验收。网页可勾选进度，Markdown 可复制到自己的笔记。
- [完整资源库](docs/resources.md)收录 **91 条入口**，含 8 条 B 站视频或合辑、5 条抖音、6 条 TikTok、12 个练习入口和 11 个公开仓库，以及中英文课程、文章与标准。附学习顺序、门槛、选看章节和短视频出处。
- [五个实验与答案](labs/README.md)从纸上判断走到本地 Python 和 SQL。使用合成样本，参考程序仅依赖 Python 3 标准库。
- [专项进阶与作品评分](docs/advanced.md)涵盖安全运营、应用安全、云安全与身份治理、风险治理、AI 应用安全。每条都有 90 天计划。
- [术语与模板](docs/terms.md)附每周笔记、一页交接单和项目说明范本。

## 离线使用与边界

解压学习包，双击 `index.html`。正文、周计划、资料索引与样例可离线读，外部课程和平台需要联网。进度保存在当前浏览器，建议定期导出。换设备、换文件路径或切换在线与离线版后可手动导入。

只在本人设备、合成数据或明确授权的学习环境中练习。公开前移除个人信息、令牌与私密配置。课程和文章仅链接原站，外部资料权利归原作者或平台。热度与可访问性说明见[资料索引](docs/resources.md)。整理于 2026-12-29。
