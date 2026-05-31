# hermes agent生产化部署实战

## 核心内容

hermes agent生产化部署实战#hermes #ai #agent #爱马仕猜你想搜hermes agent中文教程5小时前 中国香港

## 图文/视频要点

【图片内容转文字】
【第1张图片】
**1. 图片文字内容提取：**

全文2508字 | 阅读需6分钟
hermes agent
生产化部署实战
hermes生产化需解决Gateway托管、Cron
稳定执行等五大核心问题，确保24/7稳定
运行。

【第2张图片】
### 1. 图片文字内容提取

很多人把 hermes 跑起来之后，就觉得自己已经生产化了。其实真正能 24/7 稳定运行的生产化，和简单挂后台差得很远。

真正的生产化，需要同时解决五个核心问题：

Gateway 被托管，Cron 稳定执行，多 agent 不串状态，安全与恢复链路完整。

# 1. Gateway:从 cli 命令到生产级控制面

先定一个标准：只要 Gateway 还只是你手动敲出来的进程，它就还不是生产级控制

---

【第3张图片】
**1. 提取的文字内容：**

面。

开发环境可以前台跑：

hermes gateway run

到了服务器上，直接交给服务管理器。

Linux 优先用 systemd：

hermes gateway install

systemctl enable --now hermes-gateway

systemctl status hermes-gateway

journalctl -u hermes-gateway -f

如果本来就在容器环境里，直接交给
Compose：

【第4张图片】
### 1. 提取的文字内容

```text
version: "3.8"

services:

hermes-main:

image: nousresearch/hermes-agent:latest

restart: unless-stopped

command: gateway run

volumes:

- ~/.hermes:/opt/data

验收只看三件事：能自启动，能自动拉起，
日志可追就可以了～

# 2. Cron:不是
```

【第5张图片】
**1. 图片文字内容提取：**

定时器,是无状态执行
系统

hermes 的 Cron 不是独立系统，它由
Gateway 定时 tick。Gateway 掉了，Cron
就会一起失效。

先确认时区：

timedatectl

再创建任务：

hermes cron create "30 8 * * 1-5" "生成今日
币圈 市场日报并发送到 Telegram"

hermes cron list

hermes cron status

***

【第6张图片】
### 1. 图片文字内容提取

这一节真正要记住的只有一句：Cron 每次执行，都是 fresh session。

所以任务不要依赖聊天里的临时上下文。固定流程，优先沉淀成 skill，再交给 Cron 调度：

hermes cron create "0 9 * * *" "生成今天的市场简报并投递到 Telegram" --skill market-brief

然后补一条巡检任务：

每小时执行一次链路自检：检查 Gateway 是否可响应、目标平台是否可投递。

如果一切正常，只返回 [SILENT]。

如果失败，立即把错误发到告警频道。

---

【第7张图片】
### 1. 文字内容提取

**# 3. Profile:多**
**agent 隔离的真正**
**边界**

多 agent 不是多开几个进程，而是先把
profile 拆开。

hermes profile create coder --clone

hermes profile create reviewer --clone

然后分别安装各自的 Gateway 服务：

coder gateway install

reviewer gateway install

每个 profile 都有自己的

---

【第8张图片】
**1. 提取的文字内容：**

config.yaml、.env、memory、sessions、
skill、cron jobs 和 gateway state。

生产环境里，至少把这几项拆开：

不同 profile，用不同 bot token

不同 profile，用独立 hermes_HOME

不同 profile，分别维护各自的 cron、
memory、skill

必要时拆不同端口和运行目录

如果两个 profile 误用了同一个 bot token，
官方有 token lock，会阻止第二个 Gateway
启动。

# 4. 安全与可靠性:纵

【第9张图片】
**1. 提取的文字内容**

深防御,而不是单点开关
这一节只做四件事：收入口、定审批、做恢复、管变更。
先收入口：
Telegram_ALLOWED_USERS=123456
789
GATEWAY_ALLOW_ALL_USERS=false
再定审批：
approvals:
mode: smart
timeout: 60

【第10张图片】
**1. 图片文字内容提取：**

smart 或 manual 更适合生产环境。

如果任务会频繁碰 shell、文件系统或者外部脚本，terminal backend 直接放进容器边界。

然后补恢复链路。

先做备份：

hermes backup --quick --label "pre-upgrade"

hermes backup -o /backup/hermes-full.zip

恢复时导入：

hermes import /backup/hermes-full.zip

最后处理变更。

***

【第11张图片】
**1. 提取的文字内容：**

mcp server 的 include / exclude 、
enabled、resources / prompt、认证头这
类改动，优先重载：

/reload-mcp

而像 Gateway token 、.env 、profile
service、核心运行参数这类改动，直接按服
务重启流程处理。

只看server 是否支持并发，工具暴露是否最
小化，不同 Bot 是否做了权限切分。

# 5. 生产验收
checklist:你是否
真的上线成功

上线前，把下面这份单子过完：

***

【第12张图片】
### 1. 图片文字内容提取

- Gateway 已由 systemd / launchd / Compose 托管
- Gateway 重启后可自动恢复，日志可追
- Cron 已验证依赖 Gateway 正常运行
- Cron prompt 按 fresh session 设计
- 已有主动探活或静默巡检任务
- 多 profile 已拆分 token、状态目录、必要端口
- mcp server 已检查并发能力和工具暴露范围
- 已配置 allowlist 或 pairing，没有裸奔开放入口
- approvals.mode 设为 smart 或 manual
- 高风险任务已放入容器边界执行

【第13张图片】
**1. 图片文字内容提取：**

- 已建立备份与恢复流程
- 配置更新流程已区分 reload 和 restart