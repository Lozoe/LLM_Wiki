# 折腾openclaw🦞一天后的大实话

## 核心内容

折腾openclaw🦞一天后的大实话前两天看到全网都在吹 OpenClaw。
在聊天软件里就能指挥的个人助理，自动化什么都能干。听着确实像未来。
	
我花了大半天折腾。结论是：如果你不是极客，别碰。
	
先说安装。要科学上网——这一条就筛掉大部分人了。然后你得打开命令行，装 node、装 git，按提示一步步跑。如果你看到"命令行"三个字就想关页面，这东西就不是给你设计的。
	
而且为了防止它乱动你的文件，官方建议你找一台空闲的机器来跑。mac mini 或者 vps，随便你。反正你的主力电脑最好别让它碰。
	
装完之后也不太平。我按教程走了一遍，引导流程没出来，网关没启动，自检工具的提示模棱两可。折腾了快两小时才打开管理界面。配置项不算多，但第一次全靠猜。
	
用的时候还有一层门槛：你得在特定的聊天软件上跟 bot 对话。这些软件本身就不在大多数人的日常里。
	
最后是成本。OpenClaw 每开一次新对话都要占一截上下文，几轮聊下来轻松烧掉几万 token。
	
你说用免费 api？wavespeed 和 nvidia 确实给 Minimax K2.5 开了限免。结果排队排到心态爆炸，响应慢到怀疑人生。
	
免费的永远是最贵的。你省的钱全折进了时间里。
	
所以什么样的人适合折腾 OpenClaw？
	
有命令行基础的。已经在高强度使用 Cursor、Claude Code 这些工具的。想把现有工作流搬到自动化的。有时间精力、享受折腾过程的。
	
如果这四条你一条都不沾，真心建议别碰。省下来的半天够你用 Cursor 做一个完整的小项目了。
	
AI 工具不是越新越好，是越适合你越好。

## 图文/视频要点

【图片内容转文字】
【第1张图片】
### 1. 图片文字内容提取

**顶部对话区域：**
*   **右侧紫色气泡：** 现在 token usage是多少 08:51✓✓
*   **左侧深灰色回复框：**
    *   当前会话：
    *   • 输入： 682 token
    *   • 输出： 399 token
    *   • 总计： 1081 token
    *   • [被遮挡]k/102k (29%) 08:51

**中间覆盖的大字与标签：**
*   **红色小标签：** 避坑警告
*   **右侧紫色气泡（部分被遮挡）：** /models ✓✓
*   **被遮挡的左侧文字（隐约可见）：** Se... custom-llm-wavespeed-ai...
*   **红色巨大横幅：** 别碰 OpenClaw
*   **红色小字：** 除非你满足这 4 条

**底部对话区域：**
*   **右侧紫色气泡：** /status 08:52✓✓
*   **左侧深灰色回复框（详细状态）：**
    *   🦞 OpenClaw 2026.2.13 (203b5bd)
    *   🧠 Model: custom-llm-wavespeed-ai/Minimax/Minimax-m2.5 · 🔑 api-key c7567f...040307 (models.json)
    *   🧱 token: 28k in / 122 out
    *   📚 context: 30k/102k (29%) · 🧹 Compactions: 1
    *   🧵 Session: agent:main:main • updated just now

**右下角水印：**
*   小红书

---

【第2张图片】
**1. 图片文字内容提取**

**顶部命令行及版本信息：**
*   `openclaw git:(main) openclaw status`
*   `OpenClaw 2026.2.13 (203b5bd) - Because texting yourself reminders is so 2024.`

**中间状态表格区域（部分左侧文字被遮挡）：**
*   `claw status` (推测完整为 openclaw status)
*   `view`
*   表头：`Value`
*   内容：
    *   `http://192.168.1.27:18789/`
    *   `macOS 12.6.3 (arm64) · node 22.22.0`
    *   `off`
    *   `reachable 33ms · auth token ·`
    *   `.6.3`
    *   `none`
    *   `30m (main)`
    *   `1 active · default Minimax/Minimax-m2.5 (102k ctx) · ~/.openclaw/agent/main/sessions/sessions.json`

**醒目的红色叠加文字块：**
*   `4道门槛`

**红色块下方隐约可见的灰色小字：**
*   `挡住 90% 想试的人` (推测，部分被遮挡)

**白色叠加长条文字块：**
*   `科学上网 · 命令行 · debug靠猜 · token烧钱`

**中间警告与提示信息区域：**
*   `gateway.bind is not loopback but no gateway.auth.ratelimit is configured. Without rate limiting, brute-force auth attacks are no...`
*   `fix: Set gateway.auth.ratelimit (e.g. { maxAttempts: 10, windowMs: 60000, lockoutMs: 300000 }).`
*   `Some gateway.nodes.denyCommands entries are ineffective`
*   `gateway.nodes.denyCommands uses exact command-name matching only. - Unknown command names (not in defaults/allowCommands): camer...`
*   `fix: Use exact command names (for example: canvas.present, canvas.hide, canvas.navigate, canvas.eval, canvas.snapshot, canvas.a2...`
*   `Credentials dir is readable by others`
*   `/Users/yipengzhang/.openclaw/credentials mode=755; credentials and allowlists can be sensitive.`
*   `fix: chmod 700 /Users/yipengzhang/.openclaw/credentials`
*   `report: openclaw security audit`
*   `probe: openclaw security audit --deep`

**底部表格区域（Channels/Models）：**
*   表头：`nnel` (推测为Channel), `Enabled`, `State`, `Detail`
*   内容：`egram` (推测为Telegram), `ON`, `OK`, `token config (8353...6P3I · len 46) · accounts 1/1`

**底部表格区域（Sessions）：**
*   表头：`Kind`, `Age`, `Model`, `token`
*   内容：`rt:main:main` (推测为part:main:main), `direct`, `4m ago`, `Minimax/Minimax-m2.5`, `63k/102k (61%)`

**底部链接及更新提示：**
*   `https://docs.openclaw.ai/faq`
*   `troubleshooting: https://docs.openclaw.ai/troubleshooting`
*   `e available (npm 2026.2.14). Run: openclaw update` (推测完整为 New version available)

**右下角水印：**
*   `小红书`

---

【第3张图片】
**1. 图片文字内容提取：**

免费的永远是最贵的
——
你省的钱全折进了时间里

【第4张图片】
**1. 图片文字内容提取**

**顶部及左上角：**
OPENCLAW
GATEWAY DASHBOARD
Config
Edit ~/.openclaw/openclaw.json config
Settings
valid
No changes

**左侧导航栏（Sidebar）：**
Chat
Control
Overview
Channels
Instances
Sessions
Usage
Cron Jobs
Agent
agent
skill
Nodes
Settings
Config
Debug
Logs
Resources

**中间主要区域（叠加的大标题与列表）：**
什么人适合折腾？
All Settings
Environment
Updates
agent
Authentication
Channels
Messages
Commands
Hooks
skill
tool
Gateway
Setup Wizard

**中间叠加的红色列表文字：**
√ 有命令行基础
√ 已在用 Cursor / Claude Code
√ 想自动化现有工作流
√ 有时间精力 享受折腾

**右侧信息栏：**
Setup Wizard
Setup wizard s
Last Run At
2026-02-14T13:45
Last Run Command
onboard
Last Run Commit
Last Run Mode
local
remote
Last Run Version
2026.2.13

**右下角水印：**
小红书

---

## 有价值的补充讨论

- 这是一个很正面的评论，用户在认可博主的分享，说部署虽然有门槛但是配好了很省时间。 我需要以小红书博主的身份回复：1. 简短友好，不超过30字2. 热情有礼貌3. 可以适当表情4. 如果用户询问具体问题，给出友好建议5. 绝对不要
- 人物识别与分类：需要调用支持人脸识别的 AI 模型（如 FaceAnalysis 或特定的视觉llm），让 OpenClaw 读取每张照片，识别出人脸并进行比对。根据识别结果，将照片归类到不同的人物文件夹中。 场景相似度判断：这需要用到图像相似度算法或视觉llm的 embedding 能力。OpenClaw 可以让 AI 比较同一场景下多张照片的相似度，判断哪些是重复或近似的。 质量评估与筛选：通过图像质量评估模型（IQA）来打分，让 AI 判断哪张照片的清晰度、构图、光线更好，从而保留最佳的一张。 【操作前提】 技术基础：你需要有命令行操作经验，能配置模型 api（如 Minimax、Claude 等），并可能需要编写或修改 JSON 格式的技能（Skill）文件来定义这个工作流。 成本考虑：处理几十 G 的照片会消耗大量的 token，如果使用云端 api，会产生不小的费用。建议先在小样本上测试成本。 安全风险：OpenClaw 权限很高，操作不当可能误删文件。 强烈建议先在非主力电脑或虚拟机上测试 ，并对重要照片提前做好备份。 如果你不熟悉这些技术，可以考虑使用一些现成的照片管理软件（如 Adobe Lightroom、Google Photos 或国产的 KolourPaint），它们内置了人脸识别和去重功能，对普通用户更友好。 ...展开