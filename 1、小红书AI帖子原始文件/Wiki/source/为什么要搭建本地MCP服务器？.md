# 为什么要搭建本地mcp服务器？

## 核心内容

为什么要搭建本地mcp服务器？如何在15分钟内完成?
我已经使用mcp好几个月了，如果你还不熟悉mcp，那这篇文章你别错过。
mcp是什么？英文全称：Model context protocol，中文描述：模型上下文协议，是Anthropic公司开发的开放标准，用于将AI模型连接外部工具和数据源。可以把他理解为llm和实际功能之间的api层。

## 图文/视频要点

【图片内容转文字】
【第1张图片】
### 1. 图片文字内容提取

**标题：**
为什么要搭建本地
mcp服务器？（如
何在15分钟内完成）

**正文第一段：**
我已经使用mcp好几个月了，如果你还不熟悉
mcp，那这篇文章你别错过。

**正文第二段：**
mcp是什么？英文全称：Model context
protocol，中文描述：模型上下文协议，是
Anthropic公司开发的开放标准，用于将AI模型连
接外部工具和数据源。可以把他理解为llm和实际
功能之间的api层。

**正文第三段：**
市面上已经有很多预构建的mcp服务器。如连接
GitHub，google drive，数据库等。你可以把它们
集成到Claude桌面应用和VS code立即使用，但
是，好学的你当然想自己创建一个！

**底部页码：**
1 / 10

---

【第2张图片】
以下是图片中的文字内容提取及视觉内容描述：

### 1. 文字内容提取

现在市面上大部分的mcp服务都是通用解决方案，
但你的工作，生活是具体的某个，通用的不一定完
全符合你要求，所以你可以定制一个更好用的。

这里列一下可能使用的场景

1. 你有一个本地的SQLite数据库，然后你需要在
使用Claude桌面的时候可以去查询这个本地的
数据库；
2. 你有个本地的内部资料，里面都是你写的
markdown，你想通过对话的方式让Claude快
速找到里面内容；
3. 项目有固定的流程和脚本，你想让Claude快速
自动调用；

提前准备

3.10及其以上版本的Python；如果你更喜欢
Typescript，也是有官方的SDK的，我用Python
作为服务比较多，所以以Python为例；

2 / 10

---

【第3张图片】
**1. 图片文字内容提取**

最简单的服务

这里提供仅需10行左右代码就可以运行的mcp服务器，这里提供了一个可查询固定目录的本地文本文件的功能：

```Python
from fastmcp import FastMCP
from pathlib import Path

mcp = FastMCP("Local Notes Search")

NOTES_DIR = Path.home() / "notes"

@mcp.tool()
def search_notes(query: str) -> str:
    """Search through local notes fil
es for a keyword."""
    results = []
    for f in NOTES_DIR.glob("*.md"):
        content = f.read_text()
```

3 / 10

---

【第4张图片】
### 1. 图片文字内容提取

**代码块区域：**
```Python
if query.lower() in content.lower():
    results.append(f"**{f.name}**\n{content[:200]}")
    if not results:
        return f"No notes found matching '{query}'"
    return "\n\n".join(results)
```
*(注：图片中代码因排版宽度原因存在断行，如 "content.l" 与 "ower()"，"f.nam" 与 "e"，"match" 与 "ing"，上方已按代码逻辑还原为完整语句，若需严格按视觉换行提取如下：)*
`if query.lower() in content.l`
`ower():`
`    results.append(f"**{f.nam`
`e}**\n{content[:200]}")`
`    if not results:`
`        return f"No notes found match`
`ing '{query}'"`
`    return "\n\n".join(results)`

**正文区域：**
这是一个完整的mcp服务，是不是很简单？就一个文件提供了一个工具，如果你连接了Claude桌面，你可以和Claude说：在我的笔记中搜索任何关于项目截至日期的内容它就会在你本地响应了。

**标题区域：**
如何连接Claude Desktop?

**底部页码：**
4 / 10

---

【第5张图片】
**1. 图片文字内容提取：**

打开Claude的配置文件，mac路径为
~/Library/Application
Support/Claude/Claude_desktop_config.json;
Windows路径
为%APPDATA%\Claude\Claude_desktop_config.json;
再输入你的配置数据进去：

{
    "mcpServers": {
        "local-notes": {
            "command": "Python",
            "args": ["/path/to/your/server.py"]
        }
    }
}

5 / 10

*(注：原文中 "Claude_desktop_config.json" 和代码中的路径因排版原因发生了换行，上述提取已将其还原为完整语义，若严格按视觉换行则为 "Claude_desktop_conf\ng.json;" 和 "server.\npy"]")*

【第6张图片】
### 1. 图片文字内容提取

配置后重启你的Claude desktop就行了；

如何让你的mcp更实用？

掌握上面的方法后，你可以添加更多的功能，如下，一个mcp服务器运行着几个工具：

```Python
from fastmcp import FastMCP
from pathlib import Path
import json

mcp = FastMCP("My Local tool")

NOTES_DIR = Path.home() / "notes"
DATA_DIR = Path.home() / "data"

@mcp.tool()
def search_notes(query: str) -> str:
```

6 / 10

---

【第7张图片】
**1. 图片文字内容提取**

```Python
"""Search local markdown notes fo
r a keyword."""
results = []
for f in NOTES_DIR.glob("*.md"):
    content = f.read_text()
    if query.lower() in content.l
ower():
    results.append(f"{f.nam
e}: {content[:150]}")
    return "\n".join(results) if resu
lts else "No matches found."

@mcp.tool()
def list_notes() -> str:
    """List all available notes."""
    files = sorted(NOTES_DIR.glob("*.
md"))
    return "\n".join(f.name for f in
files) if files else "No notes foun
d."

@mcp.tool()
def read_note(filename: str) -> str:
```

7 / 10

---

【第8张图片】
**1. 图片文字内容提取：**

```Python
"""Read the full content of a specific note."""
path = NOTES_DIR / filename
if not path.exists():
    return f"File {filename} not found."
return path.read_text()

@mcp.tool()
def query_json_data(filename: str, key: str) -> str:
    """Look up a key in a local JSON data file."""
    path = DATA_DIR / filename
    if not path.exists():
        return f"File {filename} not found."
    data = json.loads(path.read_text())
    if key in data:
        return json.dumps(data[key], indent=2)
```

8 / 10

【第9张图片】
**1. 图片文字内容提取：**

```text
return f"Key '{key}' not found in {filename}."

上面四个工具，你都不需要部署，直接让Claude去查询笔记，读取特定文件、从本地json中提取数据，都不用联网就能实现；

啥时候用远程？啥时候用本地？

如果你需要在你自己电脑上做一些事情，比如处理文件，查询本地数据库，你的数据敏感不能往外传或者只能用内网，那本地就很有意义；而且对于个人效率提升和做一些实验性工具，本地是最佳的。

如果你服务器本身就在外网，不在本地，而且，需要24小时可用，不依

9 / 10
```

【第10张图片】
**1. 图片文字内容提取：**

赖你的电脑是否开关机，或者是需要其他服务触发，团队共享，就只能用远程的了。

10 / 10