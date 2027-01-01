# 关掉隐私开关，代码还是被传了

今天三件事：ChatGPT 桌面版在关掉分析后仍上传本地代码改动，OpenAI 承认是 6 月起的 bug；Claude 桌面版被指经伪装域名向第三方 Sift 发送对话标题；SpaceX 旗下团队开放 Grok 5 beta，成绩多为自述。

📌 今天最重要的三件事

1. OpenAI 承认：桌面版关掉分析后仍上传本地代码改动
原生运行时确实关了分析，Electron 前端另走一条路，这不是用户配错。OpenAI 尚未说明此前上传数据的留存与删除，也没说影响多少用户。

2. Claude 桌面版经伪装域名，向 Sift 发送私人对话标题
Anthropic 的子处理方名单列了 Sift，但没写过共享范围，也没提 CNAME 伪装。这次信标里没有消息正文，Anthropic 暂无置评。

3. Grok 5 开放 beta：AA 指数 60，表内排第三
多数成绩来自 SpaceX、特斯拉自家工程基准，属厂商自述。同一页上 HLE-Diamond 它是 60.2%，Opus 5.6 是 75.9%。仅限申请，独立评测还没有。

— 隐私开关 —
· OpenAI：已关闭相关功能，服务端丢弃上传事件
· 开发者复核：Sift 追踪器 Mac、Windows 版都有
· 用户就 Umber Finch 起诉 Anthropic

— 模型与算力 —
· River-1-Base：2.66T 开放权重模型
· 阿里发布 Qwen-Audio-4 语音模型
· 小米发布 Xiaomi-Robotics-2 机器人基座模型

— 开源与工具 —
· mattpocock/skills：agent 技能库
· firecrawl：给 agent 用的网页抓取基础设施
· MinerU：文档转 LLM 可读格式

一句话：隐私开关在不在起作用，目前全靠外人去验证。

你会因此换掉桌面版，改用命令行或 API 吗？

#人工智能 #AI日报 #ChatGPT #OpenAI #Claude #Anthropic #Grok5 #隐私安全 #开发者 #科技资讯
