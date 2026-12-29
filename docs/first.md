[学习首页](../README.md) · [第一周](../docs/first.md) · [周计划](../docs/plan.md) · [资源库](../docs/resources.md) · [练习](../labs/README.md) · [进阶](../docs/advanced.md) · [速查与模板](../docs/terms.md)

# 第一次学网安的七天

这周只需要文件管理器、文本编辑器和浏览器。每天留出 20–40 分钟，周末再用一小时重做。手里只有手机时，先在备忘录画文件树、做消息判断，等有电脑再补终端练习。

## 第 1 天 · 写下第一份记录

1. 在桌面空白处右键，选“新建 → 文件夹”，命名为 net-study。打开它，再新建 notes 和 copies 两个文件夹。
2. 在 Windows 开始菜单搜索“记事本”，打开后写一句“我今天能自己找到这个文件”。按 Ctrl + Shift + S 或选“文件 → 另存为”，找到桌面上的 net-study，再进入 notes，保存成 day1.txt。Mac 可在文本编辑中先选“格式 → 制作为纯文本”。
3. 关掉记事本，从桌面重新找到它，双击检查。看不到 .txt 时参照 [微软支持 · Windows 文件扩展名](https://support.microsoft.com/zh-cn/windows/experience/storage-filemanagement/common-file-name-extensions-in-windows)。已经显示 .txt 就别再加一次。

试着回答下面的问题。哪个是文件名，哪个是扩展名，哪个是它的上一级文件夹？答案依次为 day1.txt、.txt、notes。

## 第 2 天 · 把文件地址画出来

```text
net-study/
├── copies/
└── notes/
    └── day1.txt
```

文件夹像抽屉。路径是告诉别人该依次打开哪些抽屉。把当前文件夹想成起点，从 net-study 去找笔记要走 notes/day1.txt，从 notes 出发只用 day1.txt。Windows 的路径常用反斜杠。完整路径通常还包含盘符或用户目录，不用把它贴到网上。

## 第 3 天 · 第一次打开终端

Windows 先用文件资源管理器进入 notes。点击上方的地址栏，输入 `powershell` 后回车。在新窗口逐行输入下面两条命令，每行最后按一次回车。

```powershell
Get-Location
Get-ChildItem
```

第一条问“我在哪里”，第二条问“这里有什么”。正常应看到路径末尾是 notes，列表里有 day1.txt。路径不同就关掉窗口，回到 notes 重新打开。参考 [微软 · Get-Location](https://learn.microsoft.com/zh-cn/powershell/module/microsoft.powershell.management/get-location) 和 [微软 · Get-ChildItem](https://learn.microsoft.com/zh-cn/powershell/module/microsoft.powershell.management/get-childitem)。

macOS 打开“终端”，输入 `cd `（保留空格），把 notes 文件夹拖到窗口后回车，再依次输入 `pwd` 和 `ls`。Linux 可在 notes 内右键“在终端打开”，再执行同样两条查看命令。它们都只读取信息。

## 第 4 天 · 观察操作系统

看 [计算机科学速成课 · CrashCourse字幕组](https://www.bilibili.com/video/BV1EW411u7th/?p=18) 的 P18。打开记事本，Windows 按 Ctrl + Shift + Esc 打开任务管理器，macOS 用活动监视器，Linux 用系统监视器。观察应用出现，再正常退出应用。别结束其他进程。

写一句话解释“为什么关掉程序后，已保存的文件还在”。应用运行时会产生进程，已保存的文件留在存储设备上。进程退出，未保存的修改可能丢失。

## 第 5 天 · 第一次做恢复演练

把 day1.txt 复制到 copies，命名为 day1-v1.txt。只编辑 notes 里的练习文件并保存。再把旧副本复制回 notes，改名为 restored.txt。分别打开原文件和恢复版本，检查哪句不同。不要覆盖任何现有的个人文件。

同一块硬盘上的两份文件只能用来练习回退。硬盘损坏会同时影响两份。真正的备份还要考虑独立位置和定期试恢复。

## 第 6 天 · 拆开一个网址

在纸上写下 `https://example.org/notes`。https 表示使用的协议，example.org 是主机名，/notes 是路径。这个路径只用于举例，无需访问。

对比虚构地址 `https://example.org.notice.invalid/notes`。第二个主机名在 .invalid 之下，即使前面出现了 熟悉的字样 example.org，也和第一个不同。看到熟悉的文字或 HTTPS 都不能单独证明对方可信。把“自己打开已知的官方应用核验”写入笔记。

## 第 7 天 · 关掉教程再做一次

- [ ] 不看说明独立找回 day1.txt。
- [ ] 用两条查看命令确认目录与文件名。
- [ ] 能把文件、程序、进程说清楚。
- [ ] 能从副本恢复一句话，且未覆盖原件。
- [ ] 能在陌生通知里指出需要核实的主机名。

做不到哪项就返回对应天数。全部做到，再进第 2 周。第一周不用安装虚拟机，不用注册云服务，也不用背网络协议表。
