# 文字编辑复核 2026-12-24（第 1 轮）

## 可以过
- 头条 1 Claude 数学防护：对照 Verge 全文，12 月 21 日发布、触发领域、MathArena 约一半被拒、Opus 5.5 保留均与原文一致。
- 头条 2 Altman：对照 TechCrunch 全文与引用的原帖，「只管最强实验室」「能力上限」「安全论证」「上限可随人类能力提高」均一致；「其他领袖尚未回应」原文有。
- 头条 3 Cloudflare：对照 TechCrunch 全文，12 月 1 日起 3000%、国家级攻击者、先打非生产环境、未给绝对数均一致；「基数可能很小」是编辑推断，已用「可能」。
- 专题抽查 9 条：Kimi 文档（价格 1.2 美元、API 未开放）、Friend 999 美元与成本区间、Violet 六个应用、Muse、影子公司、Google 删除博文、Meta 眼镜、Cybercab 29995 美元，均与已读原文一致；IT之家三条只读标题，note 已写明。
- 长度：body 133/116/117，topic title ≤33，note ≤33，comment ≤43，cover 每行 ≤5，均在限内（topic title 个别 33 字，见下）。
- 禁用词扫描无命中。

## 需要看
- 头条 2 配图是作者头像（TechCrunch 作者照），与新闻无关。建议主笔用 "image_url" 换成该文自带图 https://techcrunch.com/wp-content/uploads/2026/11/GettyImages-2305723022.jpg（Getty 新闻图）。出处：https://techcrunch.com/2026/12/23/sam-altman-proposes-a-new-federal-agency-says-ai-safety-requires-the-attention-of-the-federal-government/
- 专题「Google 称 AI 搜索…」note 写了「谷歌未回应」，原文未读到此句，应删。出处：https://www.theverge.com/tech/1060907/google-admits-ai-reducing-search-traffic-websites
- 专题「Anthropic 研究员…影子公司」title 33 字，超出 32 的边缘，请核对。

## 配图
- h1：Verge 原文配图，皱眉计算器压在手写算式上，与「数学被拒」直接相关，合格。
- h2：作者头像，不合格，见上，建议换图。
- h3：Cloudflare 总部橙色横幅照片，来自 TechCrunch 该文，能说明主体，合格（属资料图，注图片来源即可）。

VERDICT: REVISE

## 主笔修改记录（第 1 轮）
- h2 配图：用 image_url 换成 TechCrunch 该文自带的 Getty 新闻图。
- Google 专题 note：已删「谷歌未回应」，改为「谷歌的说法未能核对」。
- 影子公司专题 title 缩短到 ≤32 字。
- h2 换图后 Getty 图只有 594x416，分辨率不够，改为 image_skip，并删除作者头像文件。

# 复核（第 2 轮）
- h2 头像已删除，改为 image_skip 且说明了原因，合格；h1、h3 不变。
- Google note、影子公司 title 已改，长度 29 字，在限内；事实无新增疑点。
- 重新扫描禁用词无命中。

VERDICT: PASS
