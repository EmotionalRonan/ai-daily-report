import json
D='2026-12-16'
hn=lambda i:f'https://news.ycombinator.com/item?id={i}'
def I(t,en,m,u,tm,w):return dict(title=t,en=en,metric=m,url=u,time=tm,what=w)
def S(k,n,tag,c,u,s,items):return dict(key=k,name=n,tag=tag,color=c,url=u,short=s,items=items)
gid=lambda p:'https://github.com/'+p
sec=[
S('hn','Hacker News','开发者风向','#ff6600','https://news.ycombinator.com/','HN',[
 I('研究员在 Apple 五个月没回应后公开 iOS 零日','Researcher releases iOS zero-day after no response from Apple','1640 分','https://github.com/lostfnm/hotd0g','12-15','iOS 15.0–27.3 RC 沙盒逃逸漏洞，PoC 已公开'),
 I('Ask HN：怎么才能不变笨','Ask HN: How do I stop getting dumber','538 分',hn(50906074),'12-15','讨论过度依赖 AI 后的能力退化'),
 I('循环工程的原则','Principles of Loop Engineering','507 分','https://jonathannen.com/principles-of-loop-engineering/','12-15','agent 编程的工程方法论长文'),
 I('OpenPilot 1.0','OpenPilot 1.0','490 分','https://blog.comma.ai/openpilot1.0/','12-15','comma.ai 驾驶辅助开源项目发布 1.0'),
 I('Go 团队：LLM 时代如何向 Go 贡献代码','Go Contributions in the LLM Era','292 分','https://go.dev/blog/llm-era','12-14','Go 要求贡献者先自审、能解释每一行')]),
S('reddit','Reddit','社区情绪','#ff4500','https://www.reddit.com/r/artificial/','Reddit',[
 I('r/artificial：「网络真是离谱」','The Internet is wild','2106 赞','https://www.reddit.com/r/artificial/comments/1x36tu3/the_internet_is_wild/','12-15','梗图帖，无具体新闻'),
 I('r/singularity：GTA 5、使命召唤等游戏被移植到浏览器','GTA 5, Modern Warfare 2, Halo ... ported to browser','820 赞','https://www.reddit.com/r/singularity/comments/1x38qz0/gta_5_modern_warfare_2_halo_and_many_other_games/','12-15','社区称借 AI 之力完成，待核'),
 I('r/ClaudeAI：Opus 5.5 做反编译与移植「离谱」','Opus 5.5 is INSANE at decompilation / ports','656 赞','https://www.reddit.com/r/ClaudeAI/comments/1x3nkty/opus_55_is_insane_at_decompilation_ports/','12-15','用户经验帖'),
 I('r/ClaudeAI：Chat 和 Cowork 推出 Projects，吐槽','New Projects rolling out for Chat and Cowork','358 赞','https://www.reddit.com/r/ClaudeAI/comments/1x33na4/new_projects_rolling_out_for_chat_and_cowork_oh/','12-15','用户担心功能堆叠'),
 I('r/LocalLLaMA：10–16GB 显存可跑模型排行','Every Model That Can Be Run On 10-16GB VRAM Ranked','347 赞','https://www.reddit.com/r/LocalLLaMA/comments/1x3gpyi/every_model_that_can_be_run_on_1016gb_vram_ranked/','12-15','社区整理的显存选型表')]),
S('x','X','舆论场','#111111','https://x.com/explore','X',[
 I('Anthropic 内部约 4.3 万个 agent 同时在跑','Evidence from scaling agents at Anthropic','约 170 万次浏览（转述）','https://xgbn.pages.dev/','12-16','据汇总站转述，内部公开消息 99% 以上发生在 agent 之间，待核'),
 I('Claude 可按描述生成手机主屏小组件','Claude builds Home Screen widgets','1050 万浏览（转述）','https://postcutoff.com/e/2026-12-15-ai-news-roundup-december-14-15/','12-14','Pro、Max、Ultra 测试版，转述'),
 I('ChatGPT 的 Chat 与 Work 合并为一个体验','Chat and Work are now one simplified experience','309 万浏览（转述）','https://postcutoff.com/e/2026-12-15-ai-news-roundup-december-14-15/','12-14','Pro 先上，Plus、Business 本周晚些'),
 I('卡兹克：GPT-6.3 Astra 24 小时复原圆明园','数字生命卡兹克','213 万曝光','https://xzhishu.com/tweets/a23f2354-b5b8-4d09-b4cc-c94722670387','12-14','中文 X 24 小时热推第 1'),
 I('浙大博一学生称「彻底解决 JEPA」，尚无论文代码','JEPA claim','122.7 万曝光','https://xzhishu.com/tweets/cdcbca1b-9d17-4ad0-b6a4-8bdee1ce9aa0','12-14','社区传闻，待核')]),
S('github','GitHub Trending','开源热度','#24292f','https://github.com/trending','GitHub',[
 I('heygen-com/hyperframes','heygen-com/hyperframes','+3,193 星',gid('heygen-com/hyperframes'),'12-16','今日新增最多'),
 I('BitterSecurity/Decepticon','BitterSecurity/Decepticon','+1,685 星',gid('BitterSecurity/Decepticon'),'12-16','安全方向项目'),
 I('horizon-rust/horizon','horizon-rust/horizon','+1,216 星',gid('horizon-rust/horizon'),'12-16','Rust 项目'),
 I('mksglu/context-mode','mksglu/context-mode','+968 星',gid('mksglu/context-mode'),'12-16','agent 上下文工具'),
 I('mattpocock/skills','mattpocock/skills','+953 星',gid('mattpocock/skills'),'12-16','编程 agent skills 合集')]),
S('hf','Hugging Face Papers','论文风向','#ffb000','https://huggingface.co/papers','HF',[
 I('HiDream Video：从原生生成到可编程、可交互的世界','HiDream Video','26 赞','https://huggingface.co/papers/2612.22396','12-15','视频生成与世界模型'),
 I('算子语言模型：带数值求解器精度的 PDE 世界模型','Operator Language Model','3 赞','https://huggingface.co/papers/2612.22806','12-15','科学计算'),
 I('Optio-Audio-Jev：开放的统一音频决策接口','Optio-Audio-Jev','3 赞','https://huggingface.co/papers/2612.04027','12-15','音频'),
 I('稀疏到粗的扩散：高效图像视频生成','Coarse-to-Sparse Diffusion','2 赞','https://huggingface.co/papers/2612.10446','12-15','扩散模型效率'),
 I('KV 缓存能压到多小：视觉语言导航','How Far Can We Compress? KV Caching for VLN','2 赞','https://huggingface.co/papers/2612.06975','12-15','缓存压缩')]),
S('verge','The Verge / TechCrunch','海外科技媒体','#5200ff','https://techcrunch.com/category/artificial-intelligence/','Verge/TC',[
 I('新型网络攻击盯上编程助手','A new kind of cyberattack is targeting coding agents','TC 当日','https://techcrunch.com/2026/12/15/a-new-kind-of-cyberattack-is-targeting-coding-agents/','12-15','AI-Hulud 蠕虫，385 个仓库'),
 I('据报道英伟达暂停对华出货 AI 芯片','Nvidia reportedly pauses AI chip shipments to China','TC 当日','https://techcrunch.com/2026/12/15/nvidia-reportedly-pauses-ai-chip-shipments-to-china/','12-15','转述路透社匿名消息'),
 I('纽约时报与 Google 达成 AI 授权协议','The New York Times reaches AI licensing deal with Google','Verge 当日','https://www.theverge.com/tech/1056950/nyt-google-ai-licensing-deal','12-15','新闻授权'),
 I('Wikimedia：硬件成本涨到三倍，AI 爬虫不帮忙','Wikimedia says its hardware costs have tripled','Verge 当日','https://www.theverge.com/ai-artificial-intelligence/1056516/wikimedia-wikipedia-hardware-costs-ai-bots','12-15','AI 爬虫流量'),
 I('Goodfire 融资 2 亿美元，估值 21 亿','Goodfire raises $200M at $2.1B valuation','TC 当日','https://techcrunch.com/2026/12/15/goodfire-one-of-openais-safety-auditors-raises-200m-at-2-1b-valuation/','12-15','OpenAI 安全审计方之一')]),
S('qbit','量子位','国内 AI 媒体','#2b6cff','https://www.qbitai.com/','量子位',[
 I('阿里发布世界模型 HappyOyster 1.5，画面 1 秒响应','HappyOyster 1.5','12 月 15 日首页','https://www.qbitai.com/2026/12/517377.html','12-15','新增实时文本指令控制'),
 I('国产超节点「旗舰」来了：单柜 192 卡全互连','中科曙光超节点','首页','https://www.qbitai.com/2026/12/517388.html','12-15','AI infra'),
 I('纯仿真训练效果逼近遥操，整套系统开源','仿真训练','首页','https://www.qbitai.com/2026/12/517350.html','12-15','具身智能'),
 I('正行创新开源 Lento 1.0，闭环决策快 12.5 倍','Lento 1.0','首页','https://www.qbitai.com/2026/12/517336.html','12-15','具身决策，数据为厂商自称'),
 I('国产 AI 用代码重建整个卢浮宫','国产 Flash 模型','首页','https://www.qbitai.com/2026/12/517454.html','12-16','代码生成三维场景')]),
S('ithome','IT之家','国内数码','#d9232d','https://www.ithome.com/','IT之家',[
 I('新型自复制病毒盯上 AI 编程助手','AI-Hulud','12-15','https://www.ithome.com/1/042/538.htm','12-15','改配置文件即可传染'),
 I('OpenAI 提议设立联邦 AI 监管机构','OpenAI federal AI agency proposal','12-15','https://www.ithome.com/1/042/531.htm','12-15','据美联社，主张设能力上限'),
 I('英伟达为甲骨文 AI 基建提供 157 亿美元融资（曝）','Nvidia Oracle financing','12-15','https://www.ithome.com/1/042/533.htm','12-15','据爆料，待核'),
 I('Anthropic 为 Claude Code 推出语音对话','Claude Code voice','12-15','https://www.ithome.com/1/042/535.htm','12-15','语音模式'),
 I('英伟达推出首款开源决策模型 Nemotron 3.5 Decision','Nemotron 3.5 Decision','12-15','https://www.ithome.com/1/042/532.htm','12-15','对标 Google Gemini Decision')]),
S('lobsters','Lobsters','技术社区','#8a1c1c','https://lobste.rs/','Lobsters',[
 I('Go 项目的 LLM 贡献政策','Go Contributions in the LLM Era','110 分','https://go.dev/blog/llm-era','12-14','讨论 maintainer 负担'),
 I('Oracle VirtualBox 似乎走到尽头','The Apparent End Of The Road For Oracle VirtualBox','96 分','https://www.phoronix.com/news/Oracle-VirtualBox-Apparent-End','12-15','Phoronix 报道'),
 I('MNT Research：AI 政策','MNT Research: AI Policy','90 分','https://mntre.com/media/reform_md/2026-12-12-mnt-ai-policy.html','12-12','硬件厂商的 AI 立场'),
 I('我早就有 OpenSSH 了','I Already Had OpenSSH','34 分','https://it-notes.dragas.net/2026/12/14/i-already-had-openssh/','12-14','运维笔记'),
 I('FreeBSD 15.2 发布','FreeBSD 15.2','30 分','https://www.freebsd.org/releases/15.2R/relnotes/','12-15','版本说明')]),
]
cand=[
 dict(title='iOS 沙盒逃逸零日 hotd0g 公开',url='https://github.com/lostfnm/hotd0g',why='HN 1640 分居首；一手 README，作者自述 5 个月未获回应',pick=True,status='一手（作者自述）'),
 dict(title='AI-Hulud：盯上编程助手配置文件的蠕虫',url='https://www.air.security/blog-posts/ai-hulud',why='Air 一手研究报告 + TC、IT之家跟进；385 仓库',pick=True,status='一手'),
 dict(title='据报道英伟达暂停对华出货四款芯片',url='https://techcrunch.com/2026/12/15/nvidia-reportedly-pauses-ai-chip-shipments-to-china/',why='TC 转述路透社匿名消息，影响字节阿里腾讯 350 亿美元备货',pick=True,status='转述（路透，匿名消息）'),
 dict(title='Go 项目 LLM 贡献政策',url='https://go.dev/blog/llm-era',why='HN 292 + Lobsters 110；官方政策，但属规则而非事件',pick=False,status='一手'),
 dict(title='OpenAI 提议设立联邦 AI 监管机构',url='https://www.ithome.com/1/042/531.htm',why='据美联社转述，细节未定，尚无原文备忘录',pick=False,status='待核'),
 dict(title='Anthropic 内部约 4.3 万 agent 同时运行',url='https://xgbn.pages.dev/',why='X 约 170 万浏览，但只见汇总站转述，未见原报告',pick=False,status='待核'),
 dict(title='Claude 手机主屏小组件 / ChatGPT Chat 与 Work 合并',url='https://postcutoff.com/e/2026-12-15-ai-news-roundup-december-14-15/',why='X 上热度高，但属产品小更新，无一手页',pick=False,status='转述'),
]
json.dump(dict(sections=sec,candidates=cand),open(f'work/{D}/radar.json','w'),ensure_ascii=False,indent=1)
print('ok')
