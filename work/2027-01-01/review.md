# 文字编辑 第 1 轮（2027-01-01）

## 可以过
- 头条 1：Mooth 全文、GitHub issue #71902、Digg 转述 Tibo 声明，1 MiB、“hi”、6 月 bug、功能关闭、服务端丢弃均对得上；OpenAI 声明已标“转述自 Digg”。
- 头条 2：Tom's Hardware 全文 + GitHub README；Windows 版复核、聊天标题停发（已写“据报道”）、子处理方名单与 CNAME 未披露、“信标无消息正文”均对得上。
- 头条 3：官方博客 1.8T、$2/$6、beta 半价、AA 60/59/65、HLE 60.2% vs 75.9% 均对得上。
- 专题抽查 8 条（Digg、Tom's ×2、Verge PlayStation 导语、River 官方页、GitHub 星数 ×3）无出入。长度与禁用词已扫，均在限内。

## 需要看
- 头条 3 标题“排第三”：页面表里 Opus 5.6 65、GPT-6.3 Astra 61、Grok 5 60，只是“表内六个模型里第三”，建议标题限定范围。https://spacexsi.com/news/grok-5
- 评论第 1 条写“两家都说是 bug”：只有 OpenAI 称是 bug，Anthropic 未置评，属事实错误。https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers
- 头条 2 配图 h2.jpg：Tom's 页面的 Getty 库存图（Claude 网页截图），与 Sift 事件无关，页面内其余图同为库存图，建议 image_skip。

## 配图
- 头条 1（h1.jpg）：Mooth 原文封面插画，画出“ChatGPT 开关旁 turn_diff 箭头指向 OpenAI”，与事件直接相关。通过。
- 头条 2（h2.jpg）：库存图，不通过 → image_skip（理由：配图为 Claude 网页库存截图，与事件无关）。
- 头条 3（h3.jpg）：官方 Grok 5 题图，黑底大字 GROK 5，清晰、来自官方原文页。通过。

VERDICT: REVISE

# 主笔修改记录
- 头条 3 标题改为“AA 指数 60，表内排第三”。
- 评论第 1 条改为“OpenAI 说是 bug，Anthropic 还没表态……”。
- 头条 2 配图按建议写 image_skip。

# 文字编辑 第 2 轮
- 三处均已修改，重新对照原文无出入；头条 1、3 配图保持通过，头条 2 已跳过配图并写明理由。禁用词、长度复扫通过。
- 配图复核：h1 通过，h2 跳过（有理由），h3 通过。

VERDICT: PASS
