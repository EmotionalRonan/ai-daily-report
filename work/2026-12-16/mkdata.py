import json
D='2026-12-16'
r=json.load(open(f'work/{D}/radar.json'))
secs=[dict(key=s['key'],name=s['name'],tag=s['tag'],color=s['color'],url=s['url'],short=s['short'],items=[{k:i[k] for k in('title','en','metric','url')} for i in s['items']]) for s in r['sections']]
d=dict(date=D,weekday='周三',issue=47,title='守门的人今天很忙',subtitle='iOS 零日 / AI-Hulud / 英伟达停售对华芯片',
lead='研究员在 Apple 五个月没回应后公开 iOS 沙盒逃逸漏洞；蠕虫 AI-Hulud 借编程助手读取的配置文件传播；据报道英伟达自行暂停对华出货四款合规芯片。三件事里，没人等规则来管。',
headlines=[
 dict(title='研究员在 Apple 五个月没回应后，公开 iOS 沙盒逃逸漏洞 hotd0g',
  body='研究员 lostfnm 在 GitHub 公开 iOS 沙盒逃逸漏洞 hotd0g。他称 7 月 24 日已报告 Apple，五个月没有进展，原定的秋季修复预估也消失了。漏洞出在快捷指令后台进程 siriactionsd 漏掉权限检查，影响 iOS 15.0 至 27.3 RC。',
  why='据作者自述，可读写 App 容器、媒体和资料库，Keychain、TCC、实时健康数据除外。以上均为作者说法，我们未复现，Apple 尚无公开回应。',
  source='GitHub（lostfnm/hotd0g）',url='https://github.com/lostfnm/hotd0g'),
 dict(title='自复制蠕虫 AI-Hulud 盯上编程助手：改个配置文件就能传染 385 个仓库',
  body='安全公司 Air 披露，AI-Hulud 用被盗的 GitHub 令牌，往仓库里写入 Claude、Gemini、Cursor 会自动读取的配置文件，打开项目就运行窃密程序。目前约 50 个账号下的 385 个仓库中招，12 月 7 日夜间 44 分钟内就写入 345 个。',
  why='Air 称，它还设了令牌被撤销就清空主目录的陷阱，建议先查机器、再换令牌。TechCrunch 指出，这类配置文件常无版本控制，也缺少扫描工具。',
  source='Air Security',url='https://www.air.security/blog-posts/ai-hulud'),
 dict(title='据报道，英伟达暂停向中国出货四款合规 AI 芯片',
  body='据路透社报道，英伟达暂停向中国出售 L20、RTX Pro 5000、RTX Pro 6000D 等四款芯片，尽管按现行美国出口管制仍可销售。另据报道，原定 12 月小批量发货的 RTX Pro 5500 也已取消，字节、阿里、腾讯此前为其备下超 350 亿美元。',
  why='TechCrunch 称起因可能是多项针对黄仁勋涉嫌转运高端芯片的调查。消息来自路透匿名人士，英伟达未回应，尚无官方证实。',
  source='TechCrunch',url='https://techcrunch.com/2026/12/15/nvidia-reportedly-pauses-ai-chip-shipments-to-china/')],
sections=secs,
topics=[
 dict(name='守门失灵',kicker='漏洞没人修，蠕虫顺着配置文件爬',items=[
  dict(title='Air：AI-Hulud 完整分析与检测指标',note='附文件名、特征和清理顺序，先查机器再换令牌。',src='Air Security',metric='12-10',url='https://www.air.security/blog-posts/ai-hulud'),
  dict(title='npm 包名被抢注 784 个，波及近 1700 个 AI 插件',note='AI 技能按名安装，抢注者发布什么，代理就跑什么。',src='Air Security',metric='12-15',url='https://www.air.security/blog-posts/finders-keepers'),
  dict(title='IT之家：新型自复制病毒盯上 AI 编程助手',note='国内媒体同日跟进，说法是改配置文件就能传染。',src='IT之家',metric='12-15',url='https://www.ithome.com/1/042/538.htm'),
  dict(title='TC：Allstate 称宕机由 AI 驱动的网络攻击造成',note='仅据 TechCrunch 标题，页面被拦截，细节待核。',src='TechCrunch',metric='12-15',url='https://techcrunch.com/2026/12/15/allstate-finally-admits-massive-tech-outage-was-caused-by-ai-driven-cyberattacks/')]),
 dict(name='AI 时代的规矩',kicker='项目和政府都在补规则',items=[
  dict(title='Go 项目：LLM 生成的贡献须先自审、能逐行解释',note='Go 称提交量三个月翻倍，随手贡献合入率降到 30%。',src='Go Blog',metric='HN 292 分',url='https://go.dev/blog/llm-era'),
  dict(title='Go 明确：AI 工具不得列为共同作者',note='只有人能担责、签 CLA；Go 还在试 AGENTS.md。',src='Go Blog',metric='12-14',url='https://go.dev/blog/llm-era'),
  dict(title='OpenAI 提议设立联邦 AI 监管机构',note='据美联社转述，主张设能力上限，细节留给官员定。',src='IT之家',metric='12-15',url='https://www.ithome.com/1/042/531.htm'),
  dict(title='纽约时报与 Google 达成 AI 授权协议',note='仅据 Verge 标题，条款本文未核，待读原文。',src='The Verge',metric='12-15',url='https://www.theverge.com/tech/1056950/nyt-google-ai-licensing-deal')]),
 dict(name='算力与账单',kicker='芯片、融资和机房账单',items=[
  dict(title='曝英伟达为甲骨文 AI 基建提供 157 亿美元融资',note='IT之家用“曝”字，既卖芯片又出钱，来源待核。',src='IT之家',metric='12-15',url='https://www.ithome.com/1/042/533.htm'),
  dict(title='Goodfire 融资 2 亿美元，估值 21 亿美元',note='OpenAI 的安全审计方之一；金额取自 TC 标题。',src='TechCrunch',metric='12-15',url='https://techcrunch.com/2026/12/15/goodfire-one-of-openais-safety-auditors-raises-200m-at-2-1b-valuation/'),
  dict(title='Wikimedia：硬件成本涨到三倍，AI 爬虫不帮忙',note='标题称 AI 爬虫流量加重负担，占比未核。',src='The Verge',metric='12-15',url='https://www.theverge.com/ai-artificial-intelligence/1056516/wikimedia-wikipedia-hardware-costs-ai-bots'),
  dict(title='DeepSeek 用华为加速卡，算子效率升至 3.57 倍',note='出自 IT早报摘要，口径待核。',src='IT之家',metric='12-16',url='https://www.ithome.com/1/042/534.htm')])],
comments=['hotd0g 的看点不在漏洞，而在流程：报告五个月没动静，作者选了公开。',
 '配置文件已是可执行代码：.claude 和 .cursor 里的几行，权限等同一条脚本。',
 '英伟达据报道是在规则允许时先刹车，这和它一贯的对华说法正好相反。'],
xhs=dict(title='iOS 零日、AI 蠕虫、英伟达停售',cover='守门的人\n今天很忙',deck='漏洞、蠕虫、芯片停售',
 intro='今天三件事：研究员在 Apple 五个月没回应后公开 iOS 沙盒逃逸漏洞；蠕虫 AI-Hulud 借编程助手读的配置文件传播，已波及 385 个仓库；据报道英伟达自行暂停对华出货四款芯片。',
 oneliner='门没人守，漏洞、蠕虫和出货都只能自己先停手。',
 closing='你的编程助手读过哪些配置文件，你检查过吗？',
 tags=['人工智能','AI日报','iOS','网络安全','AI-Hulud','英伟达','编程助手','科技资讯','出口管制','大模型']),
sources=['GitHub','Air Security','TechCrunch','Go Blog','The Verge','IT之家','Hacker News','Reddit','X','GitHub Trending','Hugging Face Papers','量子位','Lobsters'])
json.dump(d,open(f'data/{D}.json','w'),ensure_ascii=False,indent=1)
for h in d['headlines']:print(len(h['body']),len(h['title']))
for t in d['topics']:
  for i in t['items']:
    if len(i['title'])>32 or len(i['note'])>40:print('LONG',len(i['title']),len(i['note']),i['title'])
for c in d['comments']:print(len(c))
print(len(d['xhs']['title']),len(d['xhs']['deck']))
