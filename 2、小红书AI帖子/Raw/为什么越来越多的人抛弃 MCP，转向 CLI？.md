# 为什么越来越多的人抛弃 [[mcp]]，转向 [[cli]]？

> 抓取时间：2026/5/22 18:20:56

---

## 📎 分享链接

https://www.xiaohongshu.com/explore/69d84ccb0000000023005273?xsec_[[token]]=ABhBrr8zkX14GYs4hGvmBP75_0UjwCKmmO_r-ycjlZKxE=&xsec_source=pc_search&source=web_explore_feed

## 🔗 帖子链接

https://www.xiaohongshu.com/explore/69d84ccb0000000023005273

## 🌐 页面地址

https://www.xiaohongshu.com/explore/69d84ccb0000000023005273?xsec_[[token]]=ABhBrr8zkX14GYs4hGvmBP75_0UjwCKmmO_r-ycjlZKxE=&xsec_source=pc_search&source=web_explore_feed

## 📝 正文

为什么越来越多的人抛弃 [[mcp]]，转向 [[cli]]？#ai #[[agent]] #[[llm]] #[[openclaw]] #[[mcp]] #[[cli]] #[[llm]] #[[token]]猜你想搜[[cli]]与[[mcp]]的区别04-10

## 📊 互动数据

| 指标 | 数量 |
|------|------|
| ❤️ 点赞 | 6790 |
| ⭐ 收藏 | 7211 |
| 💬 评论 | 314 |

## 🖼️ 图片 (1 张)

![图片 1](https://sns-webpic-qc.xhscdn.com/202605221818/248d9d0a5e6c5fb879e98073bfd95066/spectrum/1040g0k031uoth7q52s005p38fktaa8bftugpl1g!nc_n_webp_mw_1)

## 🎬 视频

[视频链接](https://sns-video-v6.xhscdn.com/stream/79/110/259/01e9d839982f5d42010370039d74efede9_259.mp4?sign=4accdc58db59b53725e1ba991fb3c943&t=6a14cab3)

## 🤖 媒体内容分析

【视频内容转文字】
这是一个关于技术趋势分析的视频，主要探讨了为什么越来越多的开发者开始从 [[mcp]]（Model [[context]] [[protocol]]）工具转向 [[cli]]（Command Line Interface）工具。以下是视频的详细分段描述：

### 1. 引言：[[mcp]] 遇冷，[[cli]] 崛起 (00:00 - 01:24)

*   **画面内容**：
    *   视频以深灰色背景开始，首先出现一个带有扳手图标的黑色方块，文字显示“[[mcp]] 工具”。字幕解释 [[mcp]] 曾被誉为 [[agent]] 的万能接口。
    *   接着，一个红色的叉号打在 [[mcp]] 工具上，随后出现一个带有终端符号的方块“命令行程序”，并打上绿色的勾。
    *   列举了三个命令行例子：`ffmpeg`（视频转音频）、`grep`（搜索文件）、`magick`（调整图片大小）。
    *   引出术语“命令行界面”（Command Line Interface），简称“[[cli]]”。
    *   展示了三个知名机构/项目的 Logo 和声明：
        *   **Perplexity**：全面转向 [[api]] 和 [[cli]]，放弃 [[mcp]]。
        *   **Y Combinator**：决定用 [[cli]] 解决问题，不用 [[mcp]]。
        *   **[[openclaw]]**：都是内部工具和 [[cli]]，没有 [[mcp]]。
    *   最后提出核心问题：[[cli]] 和 [[mcp]]，到底谁才是[[llm]]工具的未来？
*   **声音内容**：
    *   旁白介绍 [[mcp]] 曾经的地位，但指出最近顶级开发者开始抛弃它，转而使用更原始的命令行程序（[[cli]]）。
    *   列举了 Perplexity CTO、Y Combinator CEO 以及火爆的 [[openclaw]] 项目都选择了 [[cli]] 而非 [[mcp]]。
    *   提出疑问：为什么专门为[[llm]]设计的 [[mcp]] 反而被古老的 [[cli]] 抢了饭碗？

### 2. [[cli]] 工具的优势之一：[[token]] 消耗小 (01:25 - 06:43)

*   **画面内容**：
    *   标题：“[[cli]] 工具的优势”。列出两点：[[token]] 消耗小、执行效率高。
    *   **[[mcp]] 的劣势分析**：展示了一个 JSON 文件（`list_issues` 工具的定义），包含名称、描述、入参格式等。指出这些信息都会传给[[llm]]，消耗大量 [[token]]。
    *   **具体案例**：以 [[openclaw]] 项目为例，用户问“最新的 3 个 issue 是什么”。
    *   在 [[mcp]] 模式下，模型需要接收所有可用工具的列表。展示了一个 [[GitHub]] [[mcp]] Server 的 JSON 文件，长达 1683 行，包含 44 个工具。
    *   使用 Tokenizer 网站计算，这段 JSON 文本（63703 字符）消耗了约 14268 个 [[token]]。旁白估算这大概要花费 3 毛钱（仅指输入成本）。
    *   **[[cli]] 模式对比**：在 [[cli]] 模式下，不需要发送 44 个工具的信息，只需要发送一个通用的“[[Bash]]”工具。
    *   展示了 [[Bash]] 工具的简短 JSON 定义（仅十几行），核心就是传入一个 command 参数。
    *   模型生成的命令是：`gh issue list --repo [[openclaw]]/[[openclaw]] --limit 3`。
    *   旁白解释，像 `gh`, `git`, `grep` 这种常见命令，模型在训练阶段已经见过，天然知道怎么用。对于冷门工具，可以通过“[[agent]] [[skill]]”（即补充文档）来解决。
*   **声音内容**：
    *   旁白详细解释了 [[mcp]] 每次调用都要把冗长的工具定义（元数据）发给模型，导致 [[token]] 消耗巨大。
    *   通过实际计算展示了 [[GitHub]] [[mcp]] Server 的庞大体积和对应的 [[token]] 成本。
    *   对比之下，[[cli]] 只需要一个简单的 [[Bash]] 接口，[[token]] 消耗几乎可以忽略不计。
    *   解释了模型如何知道 [[cli]] 命令（预训练知识）以及如何处理不熟悉的命令（[[agent]] [[skill]]）。

### 3. [[cli]] 工具的优势之二：执行效率高 (06:44 - 11:09)

*   **画面内容**：
    *   标题：“执行效率高”。
    *   **场景设定**：假设你是摄影师，要把文件夹里宽大于高的横版照片找出来，加水印，然后上传到服务器。
    *   **[[mcp]] 流程演示**：画出了复杂的流程图。模型思考 -> 调用“读取目录” -> 接收结果 -> 模型思考 -> 调用“读取图片信息” -> 接收结果 -> 模型思考 -> 调用“图像处理” -> 接收结果 -> 模型思考 -> 调用“上传” -> 接收结果 -> 模型思考 -> 给出答案。旁白强调模型是调度中心，每一步都要等模型响应，效率低。
    *   **[[cli]] 流程演示**：模型思考 -> 调用“[[Bash]]”工具 -> 模型接收结果 -> 给出答案。
    *   展示了那条复杂的 [[Bash]] 命令：`exiftool ... | xargs ... magick ... && scp ...`。
    *   解释这条命令利用了 UNIX 哲学：每个工具只做一件事（exiftool 读数据，magick 处理图像，scp 传文件），通过管道符 `|` 和 `&&` 串联。
    *   **对比灵活性**：旁白提出，如果需求变了（比如只要 4K 照片），[[mcp]] 需要重新开发工具；而 [[cli]] 只需要调整几个参数重新拼一下命令，几秒钟搞定。
*   **声音内容**：
    *   旁白通过摄影师的案例，生动对比了两种工作流。
    *   指出 [[mcp]] 模式下，模型需要在每一步都进行“思考-调用-等待”，链路长，效率低。
    *   指出 [[cli]] 模式下，模型生成一行命令后，所有操作在本地自动跑完，模型只需最后接收结果，效率极高。
    *   强调了 UNIX 系统“自由组合”的设计哲学带来的灵活性优势。

### 4. [[mcp]] 工具的优势：更可控、更安全 (11:10 - 14:30)

*   **画面内容**：
    *   标题：“[[mcp]] 工具的优势”。列出两点：更可控、更安全。
    *   **更可控（Controllability）**：
        *   回顾之前的 [[Bash]] 命令，指出如果文件名包含单引号（如 `Mark's Photo.png`），会导致 [[Bash]] 命令报错（破坏引号结构）。
        *   对比 [[mcp]] [[工具调用]]：展示 JSON 格式的入参 `{"file": "Mark's Photo.png"}`。指出 JSON 有转义规则，参数边界清晰，不会像 [[cli]] 那样产生语法冲突。
    *   **更安全（Security）**：
        *   指出 [[cli]] 的灵活性是双刃剑。展示终端界面，如果模型生成了 `rm -rf *`，本地文件可能被误删。
        *   提到云端环境（如 Make.com 自动化平台），如果允许执行任意 [[cli]] 命令，风险极大（可能搞崩服务器）。
        *   展示云端产品（如 [[Claude]] Code）虽然支持 [[cli]]，但也做了严格限制（沙箱、权限控制），成本很高。
        *   强调 [[mcp]] 是受限的设计，只能做开发者允许的事，不多也不少。
*   **声音内容**：
    *   旁白转折，说明 [[mcp]] 并非一无是处。
    *   解释了 [[cli]] 命令在处理特殊字符时的脆弱性，而 [[mcp]] 的 JSON 结构更稳健。
    *   重点强调了安全性。[[cli]] 权限过大，容易误操作（如删库跑路），在云端共享环境中是灾难。[[mcp]] 的受限设计使其在企业级应用中更安全。

### 5. 结论：未来属于谁？ (14:31 - 15:38)

*   **画面内容**：
    *   标题：“未来属于谁？”
    *   展示两个图标：左边是大的“[[cli]] 工具”（标注：效率高、省 [[token]]、适用“个人”领域），右边是小的“[[mcp]] 工具”（标注：安全、可控、适用“企业/云端”场景）。
    *   旁白总结：[[cli]] 的比重会越来越大，[[mcp]] 的比重会逐渐缩小。
    *   最终格局：[[cli]] 走向个人轻量化使用；[[mcp]] 留在企业和云端高安全要求场景。
*   **声音内容**：
    *   旁白给出最终判断：[[cli]] 将是主流，因为它更快、更便宜、更直接。
    *   [[mcp]] 不会消失，但会退守到对安全性和稳定性要求极高的企业级或云端场景。
    *   视频结束，感谢观看。

### 视频整体主题和关键信息

*   **核心主题**：探讨[[llm]] [[agent]] 开发中，[[工具调用]]接口标准的演变趋势——从 [[mcp]] 向 [[cli]] 的回归。
*   **关键信息**：
    1.  **趋势**：Perplexity、Y Combinator 等头部玩家正在放弃 [[mcp]]，转向 [[cli]]。
    2.  **[[cli]] 优势**：
        *   **省钱（[[token]] 少）**：不需要每次传输冗长的工具定义 JSON，只需传输简单的 [[Bash]] 指令。
        *   **高效**：利用 UNIX 管道哲学，一条命令完成复杂工作流，减少模型与工具的交互轮次。
        *   **灵活**：通过参数调整即可适应新需求，无需重写代码。
    3.  **[[mcp]] 优势**：
        *   **可控性**：JSON 结构避免了 [[cli]] 中的字符转义和语法错误问题。
        *   **安全性**：权限受限，防止模型执行危险命令（如 `rm -rf`），适合云端和企业环境。
    4.  **未来展望**：[[cli]] 将主导个人和轻量级开发场景；[[mcp]] 将保留在企业级、高安全要求的云端场景中。

【图片内容转文字】
【第1张图片】
**1. 图片文字内容提取**

*   **主标题文本**：[[cli]] 会取代 [[mcp]] 吗？
*   **右下角水印**：小红书

**2. 图片视觉内容描述**

*   **整体布局与风格**：这是一张极简风格的图片，设计非常简洁，类似社交媒体帖子（如小红书）的封面图或PPT的标题页。视觉重心完全集中在中央的文字上。
*   **背景**：背景呈现出深灰色或接近黑色的色调，具有明显的纹理质感，看起来像是粗糙的混凝土墙面、石板表面或者是带有噪点的黑板。这种深色背景为前景的白色文字提供了极高的对比度。
*   **文字设计**：
    *   图片中央水平排列着一行醒目的白色大字：“[[cli]] 会取代 [[mcp]] 吗？”。
    *   字体采用了粗体的无衬线字体（Sans-serif），线条硬朗、清晰，具有很强的视觉冲击力。
    *   英文“[[cli]]”和“[[mcp]]”与中文汉字大小相当，排版紧凑。
*   **其他元素**：在图片的右下角有一个非常小的半透明水印，是一个圆角矩形框，里面写着“小红书”，表明了图片的来源平台。
*   **配色**：主要由深灰/黑色（背景）和纯白色（文字）组成，属于典型的高对比度黑白配色方案。

## 💬 评论 (19 条)

### 1. **Grok**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/5fea150d37e8119496b7bbd2.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 体感上来说[[cli]]是自带门槛的，vibecoder里面会不会用git就能筛掉一大批。因此感觉两者受众不同吧。就像日常工作很多人认为[[llm]]就是聊天框。这个选题很有意义！

### 2. **Xiang**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31os91kqn146g5om9edo0vq75he3dee8?imageView2/2/w/120/format/jpg|imageMogr2/strip) 操作git有甚麼門檻嗎？

### 3. **无情**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31tqi3ukfnq605qdp6onsj7vehmumck8?imageView2/2/w/120/format/jpg|imageMogr2/strip) 说白了就是现在[[mcp]]不够好用，真正理想化的状态是ai直接用可视化gui来操控软件，因为未来没几个软件愿意给你[[cli]]接口，现在最简单的[[WeChat]]和[[QQ]]都没有吧，很多网站也不允许爬虫，你[[cli]]也做不了任何事，例如下载，获取文献，大部分网站都只允许有头浏览器访问，更复杂更高级的操作方式一定是未来需要的，否则你的ai

### 4. **无情**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31tqi3ukfnq605qdp6onsj7vehmumck8?imageView2/2/w/120/format/jpg|imageMogr2/strip) [[cli]]甚至[[mcp]]其实都是无奈之举，就是模型不够聪明导致的

### 5. **柒染**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/5ffa8132000000000101ca19.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) [[cli]]那个一条语句就能将一个稍微复杂的任务执行完，如果是[[mcp]]的话也可以用一个[[Python]]脚本将其写到一起然后一次执行吧，让模型写脚本来调用[[tool]]，而不是每次都用自然语言来输出要哪个[[tool]]和入参

### 6. **小红薯655E7A51**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/645b7e90e29f7d0acadad8aa.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 说的对，他举的例子不恰当，[[cli]]是一个流程  [[mcp]] 是一个很细的功能点，但是实际上[[mcp]] 后面也可以对应一个流程

### 7. **momo**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/62c180d108cbb7000120ff09.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 我已经被[[Python]]环境绕晕了   有没有人救救我  (不知道到底哪里的问题

### 8. **他爸是他爷爷**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/6775138f59d26cd13a2836b3.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) [[Python]]环境可以用 conda管理，需要帮忙吗？

### 9. **青青子衿**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31i1e7sl2785g5nn5vomgbtmfnb4smko?imageView2/2/w/120/format/jpg|imageMogr2/strip) [[mcp]]一般是和外部系统对接啊，比如公司原有的openapi接口可以弄成[[mcp]]，以前人掉接口，现在ai掉[[mcp]]。 本地[[cli]]处理的东西不一样

### 10. **Raphael说的对**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/634c8bbec809094009160266.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 问一个问题：[[llm]]怎么知道有哪些[[cli]]工具可用呢？又有什么参数可用，是不是还是得传interface过去，那不跟[[mcp]]一个意思了吗

### 11. **Raphael说的对**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/634c8bbec809094009160266.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 把[[cli]]使用方式写到[[skill]]里面这不是也需要传给模型？

### 12. **森焱**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31glsrfiu3i005nvhron093afff3bp58?imageView2/2/w/120/format/jpg|imageMogr2/strip) [[cli]]真有门槛吗，这不是专业必备技能吗

### 13. **九九九个太阳**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/62d83ec637c965e34bf1445a.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 都不知道门槛在哪里

### 14. **Ueki**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo318k94d3kkc6g5nnlmqog8s906gh9kh8?imageView2/2/w/120/format/jpg|imageMogr2/strip) [[cli]]适合操作内部的软件，[[mcp]]适合调用外部的软件。

### 15. **仔仔猫🎵**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo310gse5inmi505nldtt908sj7f4tjojg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 是的，比如我想传到阿里云盘，还得是阿里开放对应的[[mcp]]才行，否则得分析接口

### 16. **momo**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/63c2fe59627a7faf54815a4c.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) @问一问 总结一下这个视频的内容

### 17. **问一问**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2f031kojs3241u6g5plr93gmrfe5jkq0gvo) 这个视频主要在讲： 在[[llm]]和 [[agent]] 场景里，[[cli]] 工具正在被更多人采用，但 [[mcp]] 并不会完全消失，两者更可能是分工共存。
为什么 [[cli]] 越来越受欢迎
一是[[token]] 消耗更小。[[mcp]] 需要把很多工具的名称、描述、参数格式等元信息发给模型，上下文开销大；[[cli]] 通常只需要传少量工具说明，甚至模型已经见过常见命令。
二是执行效率更高。[[cli]] 可以通过管道、组合命令把多个步骤写成一条流程，减少模型反复思考和多次调用。
视频里还提到，Perplexity、Y Combinator、[[openclaw]] 等都在转向 [[api]] 和 [[cli]]，也说明这不只是小范围趋势。
[[mcp]] 的优势在哪里
一是更可控。[[mcp]] 通过结构化方式传递参数，不容易因为特殊字符、格式问题出错。
二是更安全。[[mcp]] 本质上是限制模型只能做指定的事，不容易像 [[cli]] 那样误删文件或执行高风险操作，因此更适合企业、云端和对安全要求高的场景。
视频的最终结论
未来更可能是[[cli]] 用于个人、轻量、本地化场景，[[mcp]] 用于企业、云端、外部服务等更强调安全和稳定性的场景。
所以不是简单的“谁取代谁”，而是适用场景不同，会逐渐分化。 ...展开

### 18. **迪卢子**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo3205189402q005or7g9o7rujgsrgoal0?imageView2/2/w/120/format/jpg|imageMogr2/strip) 真得给[[Linux]]磕一个

### 19. **墨落成白**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/62fa63baa6c0a9e449af4b7f.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 回复 迪卢子 : 精辟

---

> 由小红书浏览器自动抓取生成
