# 2026-12-23 编辑复核（第 1 轮）

## 可以过
- 头条 1（星舰）：对照 Spaceflight Now 全文，日期、22.5 小时、24 颗星链 V3、助推器一台发动机未点火、「从未复飞第三代助推器和飞船」均一致。
- 头条 2（EIM1）：对照 OpenAI 报告原文，12-17、数十个智能体、约 1.5 万条留言、60 万参数、婚礼、监控识别越权但未转人工、「没发现自行突破隔离」、完整版几天内发布，均一致。
- 头条 3（限速）：对照 Anthropic 原文，12-03、0.3% 对 12%、违规多为无意、设计上拦不住有意绕过者一致；METR 一句对照其执行摘要，一致。
- 专题抽查 9 条：METR 的 plausible、OpenRouter 127 个模型、Grammarly 300–350 万美元、Devin 25.99 美元、黑市 4100 万美元、Mistral 自报、RTX 3060 每秒 6 token，与来源一致；转述与只读标题的条目均已写「据报道」或在点评里说明。
- 长度：body 116/113/109；topic title 最长 32；note 最长 33；comment ≤47；cover 每行 5 字；deck 9 字。禁用词扫描无命中。

## 需要看
- 头条 2 配图：OpenAI 报告页唯一的图是「Safety & Alignment at OpenAI」渐变标题图，与事件无关，且页面没有别的图。建议主笔写 "image_skip"。
- 头条 3 配图：现图（Anthropic 手绘插画）只是装饰，与「等待期」内容无关；该页另有一张示意图（等待期内能力研究不可用新模型、安全工作可用，https://assets.claude.com/a40e627a4f2ed72da55f9c990ea19f56b4e62e6f.png?w=2560&q=70&fm=webp&fit=max），建议用 "image_url" 换上。
- Reddit 一栏来自 reddit-ai-trends 转述（top.json 返回的是 10 月旧缓存），其中两条标题被截断，已在热榜里标转述；不影响正文。

## 配图
- h1：Spaceflight Now 原文图，左助推器、右飞船在塔架前，与事件直接相关，清晰。通过。
- h2：纯渐变底加站点标题，不通过，建议跳过。
- h3：装饰插画，不通过，建议换示意图。

VERDICT: REVISE

# 第 1 轮修改记录（主笔）
- 头条 2：加 image_skip（OpenAI 页面只有品牌渐变图）。
- 头条 3：image_url 换成 Anthropic 原文的「等待期」示意图。
- Reddit 转述：保留，已在热榜标「转述」，不改。

# 第 2 轮复核（文字编辑）
- 重跑 fetch_images.py，用 read_file 看了 h1、h3：h1 星舰塔架接住助推器与飞船，清晰且直接相关；h3 为等待期示意图，与事件直接相关，英文文字清晰。h2 已跳过，网页不放图。
- 事实与长度同第 1 轮，无新增问题。

VERDICT: PASS
