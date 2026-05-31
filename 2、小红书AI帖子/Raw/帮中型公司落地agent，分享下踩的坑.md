# 帮中型公司落地[[agent]]，分享下踩的坑

> 抓取时间：2026/5/22 12:40:07

---

## 📎 分享链接

https://www.xiaohongshu.com/explore/6a0dcfd7000000003502553d?xsec_[[token]]=ABtGWe8JKw2WwmFJUEWOoqOd_Yv3FNwz35pzhh3mYeP9k=&source=web_explore_feed

## 🔗 帖子链接

https://www.xiaohongshu.com/explore/6a0dcfd7000000003502553d

## 🌐 页面地址

https://www.xiaohongshu.com/explore/6a0dcfd7000000003502553d?xsec_[[token]]=ABtGWe8JKw2WwmFJUEWOoqOd_Yv3FNwz35pzhh3mYeP9k=&source=web_explore_feed

## 📝 正文

帮中型公司落地[[agent]]，分享下踩的坑上个月出差的时候，朋友让我给他300人左右的公司搞ai落地，我脑子一热答应了；到今天也一个多月了，踩了不少有意思的坑
	
1. 新手开局，lint的重要性容易被忽视
	
做的第一件事是给他们搭知识库和工具集，我搭一个框架规范，他们自己往里面沉淀东西；这套东西在我自己团队跑的很成熟了，所以当时也没多想，结果跑了一周发现问题很严重
	
因为他的员工都是[[agent]]新手，不熟悉[[llm]]知识库的操作规范，也不太会管理wd，知识库被搞的又乱又冗余，索引都找不见了
	
所以又花了很长时间帮他们建立自动lint体系，把每个子目录里的[[Claude]].md都写好，也做了比较重的权限控制
	
现在反思的话，其实应该一上来就配好lint机制，否则新手入坑的兴奋感，会让整个知识库面目全非
	
2. 试点不能从中层开始，要拥抱一线员工
	
朋友一开始舍不得预算，只给中层级别的配了100刀的订阅，我跟他打赌，没人能把周额度用到50%，结果五天之后，平均用了7%
	
毕竟对中层来说，如果有活要干，两句话分配给下面人就行，但让cc做的话还得教半天，反而更费事了
	
要想把[[agent]]深入纳入工作流，必须得靠自力更生+无人甩锅的一线同学，有场景有痛点有动机，缺的只是[[token]]
	
3. 企业部署，不用做超过一个月的规划
	
刚开始搞的时候，我跟他一起画了半年甚至一年的饼，结果一个月跑完，发现当时定的规划早已没啥意义
	
有些事情计划半年搞定，然后三天有结果了；有些事情计划一个月搞定，但现在看半年都够呛
	
工具和能力迭代的实在太快了，超过一个月的计划基本都会走偏，而且随着对组织理解的深入，很多事情的解法和优先级也都会变
	
我现在觉得，企业部署不用一开始就把这事情彻底想清楚，只要保持高频review，保证及时调整方向的能力和灵活性，这样就能跑的足够快，靠规划和okr牵引已经意义不大了
	
#ai落地 #小公司运营1天前 上海

## 📊 互动数据

| 指标 | 数量 |
|------|------|
| ❤️ 点赞 | 465 |
| ⭐ 收藏 | 537 |
| 💬 评论 | 38 |

## 🖼️ 图片 (1 张)

![图片 1](https://sns-webpic-qc.xhscdn.com/202605221239/e5912bdf4d61ebccec732de6a3630695/notes_pre_post/1040g3k0320d4jnt9lc105po3j7knc0227ot0co8!nd_dft_wlteh_webp_3)

## 🤖 媒体内容分析

【图片内容转文字】
【第1张图片】
图片中未包含任何文字内容。

## 💬 评论 (16 条)

### 1. **Mark Tan 马克谭**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/5a9cab864eacab7a1ee811e2.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 知识库被搞乱的根本原因不只是新手不熟悉操作规范，更加是因为在开始之前，大家对什么东西值得进知识库，以及为什么没有共识。我做AI落地的时候，第一步不是搭工具，是把shared [[context]]建好。公司的决策逻辑、优先级、什么叫做好的output。有了这个基础，知识库自然会沉淀对的东西。没有这个，lint再严也只是在管理混乱，不是在建秩序。

### 2. **奇奇罐罐历险记**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ni114pl58004a4u09ru7obv813ds1o?imageView2/2/w/120/format/jpg|imageMogr2/strip) 有机会分享吗

### 3. **高熵认知探索**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo3206fo0q3m86g5pfctevjcv3k67l0p9g?imageView2/2/w/120/format/jpg|imageMogr2/strip) 我自己用了半年时间打磨了一个第二大脑，知识沉淀和工具集的启动和完成花了最多时间。不过，后面只要有具体任务，接入工作流程，调用[[agent]]群就方便多了，而且前面花的时间越多，后面越不容易跑偏。

### 4. **还没想好**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ncdm3so52105po3j7knc022n92n47g?imageView2/2/w/120/format/jpg|imageMogr2/strip) 很多人对基建的理解还停留在写一个[[Claude]] md

### 5. **天了噜**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/633cd92909aaa073482764ba.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 最后一段很对，很多人要么搞得特别大，要么搞得特别小

### 6. **还没想好**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ncdm3so52105po3j7knc022n92n47g?imageView2/2/w/120/format/jpg|imageMogr2/strip) 小了其实比大了好

### 7. **开心奶茶**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31l3dhnb830005o6dg9b08oqk8vmlai8?imageView2/2/w/120/format/jpg|imageMogr2/strip) 老师考虑分享step1知识库和知识沉淀相关的经验吗

### 8. **还没想好**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ncdm3so52105po3j7knc022n92n47g?imageView2/2/w/120/format/jpg|imageMogr2/strip) 没问题

### 9. **人**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31dfm5dsj08005nsp7eo09955eke2p0o?imageView2/2/w/120/format/jpg|imageMogr2/strip) 啥叫lint知识库啊？知识库是分开来做的一套东西吗

### 10. **Cyrus宇**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31q3o4kur72005pk0vil1omteg5cf5d8?imageView2/2/w/120/format/jpg|imageMogr2/strip) 确实是，工具选型和知识的沉淀，我觉得很重要。但是在这最前面，我觉得最关键还是认知的改变吧。很多人不知道AI能干嘛 不能干嘛

### 11. **还没想好**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ncdm3so52105po3j7knc022n92n47g?imageView2/2/w/120/format/jpg|imageMogr2/strip) 是的 大公司有人才储备 创业公司有vc 反倒是中间的公司是最缺认知的

### 12. **噼里啪啦**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/411309441983cdc4ce073ff8da73b5b6.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 目测KG的格局还不太大🤔

### 13. **偷得半日闲**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/65abb518e39d7572cb983fe5.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) lint 体系可以再详细介绍下吗

### 14. **GoGoGo**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31mv9phk15i004119q1n0hgmtptareqg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 是做的这家企业的企业级[[agent]]吗？企业级[[agent]]参考[[harness]]的框架建立是否合适啊？

### 15. **Cyrus**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ld8jmsrl00g5onglqs7otqevtab4qg?imageView2/2/w/120/format/jpg|imageMogr2/strip) forward deployed 实战

### 16. **还没想好**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ncdm3so52105po3j7knc022n92n47g?imageView2/2/w/120/format/jpg|imageMogr2/strip) 去了一上午就跑了 他们装修味道太大了

---

> 由小红书浏览器自动抓取生成
