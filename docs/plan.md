[学习首页](../README.md) · [第一周](../docs/first.md) · [周计划](../docs/plan.md) · [资源库](../docs/resources.md) · [练习](../labs/README.md) · [进阶](../docs/advanced.md) · [速查与模板](../docs/terms.md)

# 24 周学习计划

建议每周 5 小时，90 分钟看课、150 分钟动手、40 分钟回忆复做、20 分钟写笔记。每周只有 2–3 小时就把一周拆成两周。每周链接从左往右挑，内容相同的课只选一门。

## 电脑与账号 · 第 1–4 周

阶段目标是能找到文件，能独立核验可疑消息。

<a id="w1"></a>

### 第 1 周 · 看懂一个文件的地址

**笔记明明保存了，为什么找不到？**

- [ ] **学习**　打开第一周日程。先分清文件、文件夹、路径和扩展名。再看《计算机科学速成课》P18，把系统、应用、文件各举一例。
- [ ] **动手**　在桌面新建 net-study 文件夹，在里面建 notes，把 day1.txt 存进 notes。关闭后重新找到它，再在文件夹中打开终端，输入 Get-Location（macOS 或 Linux 用 pwd）。
- [ ] **验收**　交一张只含虚构名称的文件树。合上教程，能说出文件在哪、用什么打开、如何确认后缀。

[第一周日程](first.md)　·　[微软支持 · Windows 文件扩展名](https://support.microsoft.com/zh-cn/windows/experience/storage-filemanagement/common-file-name-extensions-in-windows) · [计算机科学速成课 · CrashCourse字幕组](https://www.bilibili.com/video/BV1EW411u7th/?p=18) · [微软 · Get-Location](https://learn.microsoft.com/zh-cn/powershell/module/microsoft.powershell.management/get-location)

<a id="w2"></a>

### 第 2 周 · 识别一条可疑通知

**“账号十分钟后冻结”该怎么判断？**

- [ ] **学习**　看 CS50 账户保护或 Cisco 个人安全章节。分清密码、第二因素与恢复码，再读钓鱼邮件提示。
- [ ] **动手**　做实验一。为三条模拟消息分别写出可疑线索和独立核验渠道。选一条短片讲给家人听。
- [ ] **验收**　不点消息中的链接，也能说出核验步骤。指出两种不能写进笔记的秘密，说明设备遗失时如何求助。

[实验1](../labs/README.md#lab1)　·　[哈佛 CS50 网络安全 · 中英字幕版](https://www.bilibili.com/video/BV1wJy3BLEe7/) · [天津市通信管理局 · 防范钓鱼邮件风险提示](https://tjca.miit.gov.cn/zwgk/wlaqgl/art/2023/art_971418a2e1b848b6aed26d41a557a3d2.html) · [Google Jigsaw · 钓鱼识别测验](https://phishingquiz.withgoogle.com/) · [二维码钓鱼 · @TikTokTips](https://www.tiktok.com/@tiktoktips/video/7427154348678876458)

<a id="w3"></a>

### 第 3 周 · 进程与文件恢复

**关掉记事本，为什么文件还在？**

- [ ] **学习**　区分运行中的进程、内存和磁盘。看 PowerShell 入门的命令帮助部分。
- [ ] **动手**　打开和关闭记事本，在任务管理器观察变化。另存一份虚构笔记，修改副本，再恢复出原文到新文件并比对。
- [ ] **验收**　交一张“应用、进程、文件”关系图和还原记录。能解释同盘副本为什么无法防范整盘损坏。

[术语与模板](terms.md)　·　[Microsoft Learn · Windows PowerShell 入门](https://learn.microsoft.com/zh-cn/training/paths/get-started-windows-powershell/) · [微软支持 · 文件历史记录与还原](https://support.microsoft.com/zh-cn/windows/experience/backup-recovery/backup-and-restore-with-file-history) · [微软 · Get-ChildItem](https://learn.microsoft.com/zh-cn/powershell/module/microsoft.powershell.management/get-childitem)

<a id="w4"></a>

### 第 4 周 · 读懂 Linux 目录和权限

**拿到一行文件信息，怎么判断谁能读？**

- [ ] **学习**　看黑马 Linux P11–16、24–26。认识绝对路径、相对路径，以及所有者、组和其他人三组权限。
- [ ] **动手**　在蓝桥练习目录用 pwd、ls 查看位置和文件。无法注册时画出日程中的文件树，手算从 notes 到 day1.txt 的相对路径。
- [ ] **验收**　解释普通文件 rw-r----- 的三组权限。当前目录在 notes 时能写出 day1.txt，从上级起能写出 notes/day1.txt。

[术语与模板](terms.md)　·　[Linux 零基础 · 黑马程序员](https://www.bilibili.com/video/BV1n84y1i7td/?p=11) · [蓝桥云课 · Linux 基础入门](https://www.lanqiao.cn/courses/1) · [MIT 缺失的一课 · 课程概览与 Shell 中文讲义](https://missing-semester-cn.github.io/2020/course-shell/)

## 网络与网页 · 第 5–8 周

阶段目标是能讲清网页从输入网址到显示的过程。

<a id="w5"></a>

### 第 5 周 · 画出家庭网络

**连上 Wi-Fi 为什么还可能打不开网页？**

- [ ] **学习**　看湖科大 P7–9、P43。认识设备、接入点、路由器和 IP 地址。多种功能可以集成在一台家用设备里。
- [ ] **动手**　画电脑、家庭路由器、服务商网络、网站四个节点。把“连不上 Wi-Fi”和“只有一个站点打不开”标在图上。
- [ ] **验收**　交一张不含真实地址的网络图。对两个现象各说两种可能，指出现有信息不能确定的原因。

[术语与模板](terms.md)　·　[计算机网络微课堂 · 湖科大教书匠](https://www.bilibili.com/video/BV1c4411d7jb/?p=7) · [一个视频搞懂计算机网络基础](https://www.douyin.com/video/7566947191534423355) · [MDN · Web 开发入门](https://developer.mozilla.org/zh-CN/docs/Learn_web_development/Getting_started)

<a id="w6"></a>

### 第 6 周 · 域名、端口与传输

**域名、IP 和端口分别告诉我们什么？**

- [ ] **学习**　看湖科大 P58–59、70。把域名解析、传输和应用服务分开。画一次缓存命中与未命中的查询。
- [ ] **动手**　在纸上拆解 https://example.org:443/guide，圈出协议、域名、显式端口和路径。用一句话对比 TCP 与 UDP。
- [ ] **验收**　能解释域名可能对应多个地址、DNS 结果不含网页正文，以及修改路径为何一般不需要换域名。

[术语与模板](terms.md)　·　[Cloudflare · 什么是 DNS](https://www.cloudflare.com/zh-cn/learning/dns/what-is-dns/) · [计算机网络微课堂 · 湖科大教书匠](https://www.bilibili.com/video/BV1c4411d7jb/?p=7) · [一张图看懂 8 种网络协议 · zhanyd](https://www.bilibili.com/video/BV1cp4y1F7sB/)

<a id="w7"></a>

### 第 7 周 · 读懂一次网页请求

**网页加载时，浏览器和服务器各做了什么？**

- [ ] **学习**　看中科大 P14、17。读 Chrome 网络面板入门。学会用“请求方法、路径、响应状态”描述一次交互。
- [ ] **动手**　完成实验二。没有网络就用附带的五条记录。选两行对比，把看到的事实与猜测分栏写。
- [ ] **验收**　提交三行观察表，能说明 200、304、404 的区别。页面出现 404 时，能解释为什么仍收到了响应。

[实验2](../labs/README.md#lab2)　·　[Chrome DevTools · 检查网络活动](https://developer.chrome.com/docs/devtools/network?hl=zh-CN) · [MDN · HTTP 响应状态码](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Reference/Status) · [计算机网络（自顶向下方法）· 中科大郑烇、杨坚](https://www.bilibili.com/video/BV1JV411t7ow/?p=14) · [小林 coding · 键入网址到网页显示](https://xiaolincoding.com/network/1_base/what_happen_url.html)

<a id="w8"></a>

### 第 8 周 · 浏览器怎样记住我

**登录后为何换个页面还能认出我？**

- [ ] **学习**　读 MDN Cookie，了解会话、HTTPS、Secure 和 HttpOnly。区分传输保护、用户身份与业务权限。
- [ ] **动手**　给虚构图书馆画“登录、收到会话标识、借书、退出”四步。另画一条只读用户请求删除书目的分支。
- [ ] **验收**　写出 HTTPS 仍无法证明的两件事，指出退出后服务端应如何处理会话，以及删除权限应在哪一步判断。

[实验2](../labs/README.md#lab2)　·　[MDN · HTTP Cookie](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Guides/Cookies) · [1 分钟带你认识防火墙](https://www.douyin.com/video/7498615239987006783) · [中国大学 MOOC · 福州大学《网络空间安全概论》](https://www.icourse163.org/course/FZU-1002765004)

## 编程与数据 · 第 9–12 周

阶段目标是能把虚构日志变成可重复核对的统计。

<a id="w9"></a>

### 第 9 周 · 写出第一个计数循环

**怎样让电脑帮我数一列“失败”？**

- [ ] **学习**　从黑马 Python P3、14–20、30、43 入手，先学字符串、变量、判断和循环。在本地 Python 3 中运行实验三的五行程序。
- [ ] **动手**　先手算 OK、FAIL、FAIL 的失败次数，再运行示例。把最后一个值换为 OK，运行前先预测输出。
- [ ] **验收**　不看示例写出遍历、判断和累加。能解释为什么计数器应在循环外初始化，空列表应输出多少。

[实验3](../labs/README.md#lab3)　·　[Python 零基础 · 黑马程序员](https://www.bilibili.com/video/BV1qW4y1a7fU/) · [Python 官方 · 在 Windows 上使用 Python](https://docs.python.org/zh-cn/3/using/windows.html) · [Python 官方下载页与安装入口](https://www.python.org/downloads/) · [Python 官方中文教程](https://docs.python.org/zh-cn/3/tutorial/)

<a id="w10"></a>

### 第 10 周 · 读一份 CSV 日志

**同一账号出现了几次失败记录？**

- [ ] **学习**　学字典、文件编码与 DictReader，参考黑马 P75–76、P85–87。读实验三的数据字典。
- [ ] **动手**　先数前六行，再补全 starter.py 的计数函数，用测试校对。只用随附的虚构数据，不导入个人登录记录。
- [ ] **验收**　输出各账号失败次数，空行或未知结果单列。测试全部通过，且能指出统计单位是记录条数。

[实验3](../labs/README.md#lab3)　·　[Python 官方 · CSV 文件读写](https://docs.python.org/zh-cn/3/library/csv.html) · [Python 零基础 · 黑马程序员](https://www.bilibili.com/video/BV1qW4y1a7fU/) · [哈佛 CS50P · Python 编程](https://cs50.harvard.edu/python/weeks/)

<a id="w11"></a>

### 第 11 周 · 用 SQL 核对统计

**按账号分组和数全部行有什么不同？**

- [ ] **学习**　牛客与 SQLBolt 二选一。先练 SELECT、WHERE，再练 GROUP BY、COUNT，最后尝试排序。
- [ ] **动手**　在实验三运行本地 SQL 对照程序。把条件从 FAIL 换为 OK，写下预期结果后复算。
- [ ] **验收**　Python 和 SQL 的失败合计相同。解释筛选前后相差哪些行，为什么用户数与事件数不同。

[实验3](../labs/README.md#lab3)　·　[牛客 · SQL 入门篇](https://www.nowcoder.com/exam/oj/ta?tpId=199) · [SQLBolt · 第 1 课 SELECT](https://sqlbolt.com/lesson/select_queries_introduction) · [Python 官方 · sqlite3 教程](https://docs.python.org/zh-cn/3/library/sqlite3.html)

<a id="w12"></a>

### 第 12 周 · 让别人能复现你的结果

**别人只拿到一份目录，能重新跑出相同结论吗？**

- [ ] **学习**　看 Git 入门视频，读 GitHub Hello World。先在模拟器分清提交和分支。
- [ ] **动手**　为实验三写说明，列出输入、Python 版本、运行命令、预期输出和限制。用虚构文字做两次模拟提交。
- [ ] **验收**　从新的解压目录跑一遍测试。说明哪次改动改变了统计结果，交付物中没有账号、令牌和本地绝对路径。

[实验3](../labs/README.md#lab3)　·　[Git + GitHub 10 分钟完全入门 · Ross-Ning](https://www.bilibili.com/video/BV1KD4y1S7FL/) · [Learn Git Branching · 可视化分支](https://learngitbranching.js.org/?locale=zh_CN) · [GitHub · Hello World 中文教程](https://docs.github.com/zh/get-started/using-github/hello-world)

## 权限与软件安全 · 第 13–16 周

阶段目标是能写出明确的防护要求和验证方法。

<a id="w13"></a>

### 第 13 周 · 谁可以读谁的文件

**已经登录的人就可以打开所有文件吗？**

- [ ] **学习**　读身份和授权概念。认识主体、资源、动作、条件与默认拒绝。
- [ ] **动手**　做实验四的权限表。给未登录者、作者、其他成员分别填写查看与删除的决定及理由。
- [ ] **验收**　六格都有明确决定。能指出“自己”和“别人”的区别，用两个反例解释只隐藏按钮为什么不够。

[实验4](../labs/README.md#lab4)　·　[Microsoft Learn · 安全性、合规性和标识概念](https://learn.microsoft.com/zh-cn/training/paths/describe-concepts-of-security-compliance-identity/) · [阿里云 · 什么是访问控制 RAM](https://help.aliyun.com/zh/ram/product-overview/what-is-ram) · [OWASP · Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

<a id="w14"></a>

### 第 14 周 · 给文件分享画风险图

**私密笔记从浏览器到存储，经过了谁？**

- [ ] **学习**　读威胁建模四问和 Top 10 的访问控制类别。识别边界、资产、故障和保护措施。
- [ ] **动手**　画浏览器、应用服务、文件存储、备份四个节点，标出信任边界。在三条数据流旁各写一个担忧和控制措施。
- [ ] **验收**　交一页图。每个担忧都能对应到保护对象、可能后果和能被检查的证据。

[实验4](../labs/README.md#lab4)　·　[OWASP · Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP Top 10 · 2025 版](https://owasp.org/Top10/2025/) · [OWASP / threat-dragon（OWASP 威胁建模工具）](https://github.com/OWASP/threat-dragon)

<a id="w15"></a>

### 第 15 周 · 写出安全的日志规范

**出了问题能查清，又不泄露隐私，要记哪些内容？**

- [ ] **学习**　对照 OWASP 日志速查表，认识事件编号、时间、操作者、对象、决定和理由。了解依赖更新需要测试的原因。
- [ ] **动手**　给实验四的拒绝事件设计一条虚构日志。删去内容正文、原始会话标识和多余联系方式。再写一次依赖更新的回退条件。
- [ ] **验收**　交出保留字段、删除字段各自的理由。能按事件号查找同一条记录，又无法从日志直接登录或读到笔记正文。

[实验4](../labs/README.md#lab4)　·　[OWASP · Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [GitHub · 关于 Dependabot 警报](https://docs.github.com/zh/code-security/dependabot/dependabot-alerts/about-dependabot-alerts) · [OWASP / CheatSheetSeries（OWASP 安全速查表系列）](https://github.com/OWASP/CheatSheetSeries)

<a id="w16"></a>

### 第 16 周 · 读懂设备和应用的记录

**看不见某条日志，能证明事情没发生吗？**

- [ ] **学习**　从微软审核类别理解日志来源与采集范围。了解标准字段的作用。
- [ ] **动手**　把系统登录、应用打开文件、服务返回拒绝分成三类。用本地样例做字段映射，添加来源、时区、缺失值说明。
- [ ] **验收**　写一份字段字典。指出两项当前记录无法回答的问题，例如某次登录是否由账号本人操作。

[实验4](../labs/README.md#lab4)　·　[微软 · 高级审核策略配置设置](https://learn.microsoft.com/zh-cn/windows-server/identity/ad-ds/plan/security-best-practices/advanced-audit-policy-configuration) · [微软 Sysinternals · 进程浏览器](https://learn.microsoft.com/zh-cn/sysinternals/downloads/process-explorer) · [ocsf / ocsf-schema（开放网络安全模式框架）](https://github.com/ocsf/ocsf-schema)

## 安全运营与响应 · 第 17–20 周

阶段目标是能根据记录写出可复核的事件判断。

<a id="w17"></a>

### 第 17 周 · 把流量与日志放在一起

**一条请求在不同位置留下哪些信息？**

- [ ] **学习**　看 SOC 基础课开头，理解安全运营中心的工作。选读 Wireshark 文件打开与数据包列表说明。
- [ ] **动手**　用实验二的记录画一条时间线。可选使用 Wireshark 打开 http.cap，认出一对请求和响应。只看教学样本。
- [ ] **验收**　区分客户端观察、网络数据和应用日志。写出时间相近仍不足以关联两条记录的原因。

[实验2](../labs/README.md#lab2)　·　[LetsDefend · SOC Fundamentals](https://app.letsdefend.io/training/lessons/soc-fundamentals) · [Wireshark · 用户手册](https://www.wireshark.org/docs/wsug_html/) · [Wireshark · 官方示例流量库](https://wiki.wireshark.org/SampleCaptures) · [Wireshark 官方下载](https://www.wireshark.org/download.html)

<a id="w18"></a>

### 第 18 周 · 按时间调查一条线索

**失败集中在哪一小段时间？**

- [ ] **学习**　选 KC7 入门案的引导题，或读 KQL 示例。理解“先限制时间，再选字段，最后汇总”的顺序。
- [ ] **动手**　做实验五。按相同账号和设备分组，在五分钟窗口标出三次失败，继续看后续记录。
- [ ] **验收**　标注触发时刻、影响范围和至少一种正常解释。能说明把全天次数当五分钟次数的后果。

[实验5](../labs/README.md#lab5)　·　[KC7 · 日志调查游戏](https://kc7cyber.com/) · [Microsoft Learn · 用 KQL 编写第一个查询](https://learn.microsoft.com/zh-cn/training/modules/write-first-query-kusto-query-language/) · [Splunk · 免费培训目录](https://www.splunk.com/en_us/training/free-courses/overview.html)

<a id="w19"></a>

### 第 19 周 · 检验告警会不会误报

**把阈值从三次改到四次，会漏掉什么？**

- [ ] **学习**　理解候选、已确认、误报、漏报和未知。看一个初级文本日志案例，先自己列问题。
- [ ] **动手**　按实验五给的额外标签，比较两个阈值的结果。保留未知标签，写出向谁索取什么证据。
- [ ] **验收**　交一张对比表，标明样本量、分母和未判定项，能说清为什么这份小样本不足以确定生产阈值。

[实验5](../labs/README.md#lab5)　·　[Blue Team Labs Online · 防守挑战](https://blueteamlabs.online/) · [CyberDefenders · 蓝队案例库](https://cyberdefenders.org/blueteam-ctf-challenges/) · [SigmaHQ / sigma（Sigma 通用日志检测规则库）](https://github.com/SigmaHQ/sigma)

<a id="w20"></a>

### 第 20 周 · 写一份交接报告

**同事只有一分钟，应该先告诉他什么？**

- [ ] **学习**　读 NIST 事件响应摘要和 CSF 六项职能。区分可观察事实、推断、决策和恢复标准。
- [ ] **动手**　用实验五写一页交接单。把风险最高的一项放在首段，写负责人、核验渠道、建议动作和复查时间。
- [ ] **验收**　另一位读者可凭行号复算数字，知道下一步由谁核实。每条推断都有替代解释或缺失证据。

[实验5](../labs/README.md#lab5)　·　[NIST SP 800-61 Rev. 3 · 事件响应](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST CSF 2.0 · 网络安全框架](https://www.nist.gov/cyberframework)

## 专项作品与复盘 · 第 21–24 周

阶段目标是能交付一份别人可以复核的作品。

<a id="w21"></a>

### 第 21 周 · 选方向并限定工作量

**我愿意反复做哪类问题？**

- [ ] **学习**　打开进阶指南，在安全运营、应用安全、云安全、治理和 AI 安全中只挑一条。按工作任务选，先不买课。
- [ ] **动手**　写项目说明，包含服务对象、问题、输入、范围、明确不做的事、三条验收条件。选择一个两周内做得完的最小版本。
- [ ] **验收**　说明谁会用这份作品作什么决定。无需提供真实数据、云账单或付费订阅就能开始。

[进阶路线](advanced.md)　·　[NIST NICE · 网络安全工作角色](https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center) · [OWASP / ASVS（OWASP 应用安全验证标准）](https://github.com/OWASP/ASVS) · [TryHackMe · SOC Level 1](https://tryhackme.com/path/outline/soclevel1)

<a id="w22"></a>

### 第 22 周 · 做出最小可交付版本

**怎样证明设计真的解决了问题？**

- [ ] **学习**　回看所选方向的入门文档，挑三条可以验证的要求，记录参考版本或日期。
- [ ] **动手**　做出一份能独立打开的报告、矩阵或脚本。给每个结论附一条样例记录，至少包含一个正常和一个异常情形。
- [ ] **验收**　交第一版作品。能把“应该更安全”改成“给定什么输入，预期是什么，实际结果是什么”。

[进阶路线](advanced.md)　·　[OWASP / CheatSheetSeries（OWASP 安全速查表系列）](https://github.com/OWASP/CheatSheetSeries) · [Kubernetes · 安全检查清单](https://kubernetes.io/zh-cn/docs/concepts/security/security-checklist/) · [OWASP · 大语言模型应用风险](https://genai.owasp.org/llm-top-10/)

<a id="w23"></a>

### 第 23 周 · 换一组数据复查

**换个时间、空值或角色，结论还成立吗？**

- [ ] **学习**　认识边界情况、回归测试和局限性。把修改前的版本保留下来。
- [ ] **动手**　给作品加三个对照样例，覆盖数据缺失、正常例外和边界条件。用一张表对比预期与实际，修正发现的问题。
- [ ] **验收**　三项结果都能重复。写出至少一处修订，或写明在什么条件下当前结论必须重做。

[进阶路线](advanced.md)　·　[GitHub · Hello World 中文教程](https://docs.github.com/zh/get-started/using-github/hello-world) · [skills / introduction-to-github（GitHub 入门）](https://github.com/skills/introduction-to-github)

<a id="w24"></a>

### 第 24 周 · 发布一份可复核的作品

**不靠口头补充，别人能读懂并复做吗？**

- [ ] **学习**　按进阶指南的十分制自评。查看 NICE 中相关任务，找出还缺的能力。
- [ ] **动手**　脱敏检查后整理 README、样例、测试和复盘。可以只在本地保存。用三分钟回答问题、证据、局限和下一步。
- [ ] **验收**　从空目录复做一次，得分至少 8 分且隐私检查通过。列出下个 90 天的三个里程碑和第一周行动。

[进阶路线](advanced.md)　·　[NIST NICE · 网络安全工作角色](https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center) · [NIST CSF 2.0 · 网络安全框架](https://www.nist.gov/cyberframework)
