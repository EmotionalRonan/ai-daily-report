# AI 日报

科技 · 人工智能 · 编程，每天早上 8 点出刊。每期三条头条、三个专题，外加九个平台的热榜，一份内容三种样式：

| 样式 | 文件 | 用法 |
|---|---|---|
| 网页版 | `reports/日期/index.html` | 直接浏览 / GitHub Pages |
| 公众号版 | `reports/日期/wechat/`：`wechat.html`（订阅号版）、`wechat_links.html`（外链版）、`header.png`（头图 900×383）、`thumb.png`（次条封面 500×500） | 电脑浏览器打开 → 全选复制 → 粘贴到公众号编辑器（样式为内联，可保留） |
| 小红书版 | `reports/日期/xhs/`：`01~08.png`（3:4 卡片，每条头条一张带原文配图）、`xiaohongshu.md`（正文与话题） | 6 张 3:4 卡片按顺序上传，正文与话题标签直接复制 |

## 最新一期

- **2027-01-01｜关掉开关，数据照样走**（ChatGPT 桌面版上传本地代码、Claude 桌面版经伪装域名通报 Sift、Grok 5 开放 beta）· [网页](reports/2027-01-01/index.html) · 公众号 reports/2027-01-01/wechat/ · 小红书 reports/2027-01-01/xhs/
- **2026-12-28｜给模型装刹车，沙盒没上锁**（Gemini 密码学护栏、英伟达占 6–9% EUV 产能、Mistral 沙盒被入侵）· [网页](reports/2026-12-28/index.html) · 公众号 reports/2026-12-28/wechat/ · 小红书 reports/2026-12-28/xhs/
- **2026-12-14｜州府告急，游戏设陷，旧锁失守**（马里兰紧急状态、Tracebit 游戏诱饵、HDCP 密钥）· [网页](reports/2026-12-14/index.html) · 公众号 reports/2026-12-14/wechat/ · 小红书 reports/2026-12-14/xhs/
- **2026-12-11｜芯片要登记，页面藏指令，读心有边界**（英伟达保留云端系统所有权、GitLab 隐藏 agent 指令、Meta 脑感知解码器）· [网页](reports/2026-12-11/index.html) · 公众号 reports/2026-12-11/wechat/ · 小红书 reports/2026-12-11/xhs/
- **2026-11-23｜AI 的外部账，这周集中到了**（设限提议、提示泄露、电力来源）· [网页](reports/2026-11-23/index.html) · 公众号 reports/2026-11-23/wechat/ · 小红书 reports/2026-11-23/xhs/
- **2026-11-21｜成果越大，越要有人验证**（黎曼猜想证明声明、Signal 挡 AI、Frostbite 自述）· [网页](reports/2026-11-21/index.html) · 公众号 reports/2026-11-21/wechat/ · 小红书 reports/2026-11-21/xhs/
- **2026-11-18｜GPT-6.2 上线，英伟达交出千亿季报**（GPT-6.2 Astra 与 Sol、英伟达 Q3、Anthropic 持股）· [网页](reports/2026-11-18/index.html) · 公众号 reports/2026-11-18/wechat/ · 小红书 reports/2026-11-18/xhs/

网页版（GitHub Pages）：https://emotionalronan.github.io/ai-daily-report/

目录结构（每期）：

```
reports/日期/
├── index.html          网页版（GitHub Pages，公众号「阅读原文」指向这里）
├── wechat/             公众号：wechat.html、wechat_links.html、header.png、thumb.png、img/（头条配图）
└── xhs/                小红书：01~08.png、xiaohongshu.md
```

排版规范：[`docs/layout.md`](docs/layout.md)

往期目录：[`index.html`](index.html)

## 热点源（每源 Top 5）

| 源 | 取法 |
|---|---|
| Hacker News | 首页按分数排序（hn.algolia.com API） |
| Reddit | r/singularity、r/LocalLLaMA、r/OpenAI、r/ClaudeAI、r/MachineLearning、r/artificial 当日 Top |
| X / Twitter | 当日科技热帖（按浏览/互动），经公开聚合页与报道交叉核对 |
| GitHub Trending | 当日 stars 增长 |
| Hugging Face Papers | Daily Papers 按点赞 |
| The Verge · TechCrunch | AI 频道最新 |
| 量子位 | 中文 AI 热点 |
| IT之家 | 数码与硬件 |
| Lobsters | 硬核编程讨论 |

## 结构

```
data/YYYY-MM-DD.json     每期数据：头条、专题（topics）、各平台热榜、编辑手记、小红书文案
scripts/build.py         生成网页版 / 公众号版 / 小红书文案 + 往期目录
scripts/cards.py         生成小红书卡片与公众号头图、封面（PIL + 思源宋体/黑体，报纸版式）
reports/YYYY-MM-DD/      成品
```

```bash
pip install pillow
python3 scripts/build.py data/2026-10-12.json
python3 scripts/cards.py data/2026-10-12.json
```

> 关键事实均核对过原始来源；标注“据报道”“社区声称”的内容尚未得到官方证实。

## 生产线

每期由四个角色依次完成，岗位说明在 `prompts/`：选题雷达（采集 9 源）→ 主笔（写稿并对整期负责）→ 文字编辑（只核对、不改稿，不通过就退回主笔）→ 视觉排版（按 `docs/layout.md` 出图）。中间产物在 `work/DATE/`。发布到公众号和小红书由人工完成。
