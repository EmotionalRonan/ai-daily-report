# 文字编辑 review 2026-12-16（第 1 轮）

## 可以过
- 头条 1：对照 GitHub README——报告日期 7 月 24 日、影响 iOS 15.0–27.3 RC、siriactionsd 缺权限检查、可读写范围与排除项，均一致；已标「作者自述、未复现」。
- 头条 2：对照 Air 原报告与 TechCrunch——385 仓库、约 50 账号、12 月 7 日 44 分钟 345 个、撤销令牌即清空主目录，均一致。
- 头条 3：对照 TechCrunch 全文——四款芯片、RTX Pro 5500 取消、350 亿美元备货、匿名消息源，均一致，已标「据报道」。
- 抽查专题 8 条（Go 两条、OpenAI 联邦机构、Air 两条、IT之家 两条、TC 标题类）：Go 提交量翻倍/合入率 30%/不得列共同作者与原文一致；OpenAI 机构据 IT之家转述美联社，已标。Allstate、NYT 条目只据标题，note 已声明待核。
- 长度：body 140/137/132；topic title ≤32、note ≤40；comment 36/44/32；cover 每行 4 字。
- 禁用词 grep 无命中。

## 需要看
- 头条 1 配图：h1.jpg 是 GitHub 自动生成的仓库卡片（仓库名+星数+一张无关的猫头像），对新闻没有说明作用。候选里其余均为 GitHub 站点装饰图。建议写 "image_skip": "仓库社交卡含无关头像，无说明力的配图"。出处 https://github.com/lostfnm/hotd0g

## 配图
- h1：不合格（见上），建议 image_skip。
- h2：来自 Air 原文页，蠕虫钻出笼子的插画，切合「蠕虫+开门」，清晰，通过。
- h3：来自 TechCrunch 原文页，英伟达标志图，与事件相关，清晰，通过。

VERDICT: REVISE

---
# 主笔回复（第 1 轮修改）
- 头条 1 配图：采纳，data/2026-12-16.json 改为 image_skip，重跑 fetch_images。其余不改。

---
# 文字编辑复核（第 2 轮）
- 头条 1 已为 image_skip，网页/公众号不再放图；h2、h3 保持通过。data 其余未变。

VERDICT: PASS
