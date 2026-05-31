# 零基础小白必看openclaw 龙虾安装教程 🦞

## 核心内容

零基础小白必看openclaw 龙虾安装教程 🦞🦞 什么是"养龙虾"？
	
openclaw（外号"龙虾"）是一个开源的 AI 助手框架
它本身不是 AI，而是一个"壳子"
连接 DeepSeek、通义千问等 AI 就能帮你自动干活！
	
✅ 查文件、写内容、对话
✅ 接入飞书自动回消息
✅ 完全开源免费
	
━━━━━ 准备工作 ━━━━━
	
🔹 Windows 10/11 电脑（64位）
🔹 能上网
🔹 30~45 分钟
🔹 不需要编程基础，不需要花钱买软件
	
━━━━━ 10步搞定安装 ━━━━━
	
1️⃣ 安装 Node.js
官网下载 22.x.x LTS 版本，一路 Next
	
2️⃣ 验证安装
PowerShell 输入 node --version 和 npm --version
	
3️⃣ 解除脚本限制
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
	
4️⃣ 安装 openclaw
npm install -g openclaw-cn@latest
	
5️⃣ 获取 DeepSeek api Key
去 platform.DeepSeek.com 注册并创建
	
6️⃣ 运行配置向导
openclaw-cn onboard --install-daemon
	
7️⃣ 启动网关服务
openclaw-cn gateway --port 18789
	
8️⃣ 浏览器访问
http://127.0.0.1:18789/?token=你的token
	
9️⃣ 开始使用！
点击"聊天"，输入你想让 AI 做的事
	
🔟 以后每次使用
打开 PowerShell → 运行启动命令 → 浏览器访问
	
━━━━━ 常见问题 ━━━━━
	
❓ 浏览器显示"拒绝连接"
→ 先启动网关服务
	
❓ PowerShell 报错"无法加载文件"
→ 输入 Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
	
❓ 忘了 token
→ 用记事本打开 ~/.openclaw/openclaw.json 查看
	
━━━━━ 重要信息请保存 ━━━━━
	
🔑 DeepSeek api Key（sk- 开头）
🔑 你设的 token
🔑 带token的完整访问地址
有问题评论区问我 👇

## 图文/视频要点

【图片内容转文字】
【第1张图片】
**1. 图片文字内容提取：**

openclaw 龙虾
保姆级安装教程
小白也能30分钟搞定
零基础 · 不需要编程 · 完全免费
使用 DeepSeek api

【第2张图片】
**1. 提取的文字内容：**

1
开始之前
准备工作很简单
| 需要准备
Windows 10 或 Windows 11 电脑（64位）
能上网就行
大约 30~45 分钟
| 不需要
任何编程基础
花钱买软件
openclaw 完全开源免费！

【第3张图片】
**1. 图片文字内容提取**

2
安装步骤（上）

1 安装 Node.js
访问 Node.js.org/zh-cn/download
下载 22.x.x LTS 版本，一路 Next

2 验证安装
以管理员身份打开 PowerShell
node --version

3 解除脚本限制
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser

4 安装 openclaw
等待安装完成，会有很多黄色警告，不用管
npm install -g openclaw-cn@latest

5 获取 DeepSeek api Key
访问 platform.DeepSeek.com
注册并创建 api Key（以 sk- 开头）

***

【第4张图片】
### 1. 图片文字内容提取

3
安装步骤（下）

6 运行配置向导
按提示选择 DeepSeek，粘贴 api Key
openclaw-cn onboard --install-daemon

7 设置 token
自己设置一串字符（如 abc123456）
这是访问密码，要记住！

8 启动网关服务
这个窗口要保持开着
openclaw-cn gateway --port 18789

9 浏览器访问
把“你的token”换成你自己设的
http://127.0.0.1:18789/?token=你的token

10 开始使用
点击“聊天”，输入你想让 AI 做的事

🎉 恭喜你！安装完成！

---

【第5张图片】
### 1. 图片文字内容提取

**顶部标题区域：**
4
常见问题 FAQ

**第一个问题块：**
? 浏览器显示“拒绝连接”？
→ openclaw 网关还没启动
→ 先在 PowerShell 运行启动命令，保持窗口开着

**第二个问题块：**
? PowerShell 报错“无法加载文件”？
→ 输入以下命令，然后输入 Y 按回车
`Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`

**第三个问题块：**
? npm install 一直卡着不动？
→ 等超过10分钟，按 Ctrl+C 中断
→ 换用这个安装脚本：
`iwr -useb https://openclaw.ai/install.ps1 | iex`

**第四个问题块：**
? 忘了自己设的 token？
→ 用记事本打开配置文件查看
`notepad ~/.openclaw/openclaw.json`

**第五个问题块：**
? 想换成其他 AI 模型？
→ 重新运行配置向导，选择其他模型
`openclaw-cn onboard`

---

【第6张图片】
### 1. 图片文字内容提取

**顶部区域：**
5
重要信息请保存
这些东西忘了会很麻烦！

**第一个卡片区域：**
DeepSeek api Key
以 sk- 开头的那串字符
这是连接 AI 的钥匙
sk-xxxxxxxxxxxxxxxxxx

**第二个卡片区域：**
你设的 token
自己在向导里设置的访问密码
比如 abc123456

**第三个卡片区域：**
带 token 的访问地址
收藏到浏览器书签，方便以后打开
http://127.0.0.1:18789/?token=你的token

**底部提示区域：**
建议截图保存或记在备忘录里
如果忘了可以打开 ~/.openclaw/openclaw.json 查看

---