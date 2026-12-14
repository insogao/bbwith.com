# SEO 改动记录

每周 SEO 托管任务每做一处改动，就在最上面加一条。改回去的也记一条。

格式：
## YYYY-MM-DD
- 页面：/path/
  - 改了什么：标题 / 描述 / 内链 / 新页面 / 技术修复（写清改前 → 改后）
  - 为什么：依据的数据（曝光、点击率、排名、索引状态，取自 data/seo/<date>.json）
  - 改前基线：28 天点击 X、曝光 Y、平均排名 Z

## 2026-12-14
- 页面：/x/、/x/premium-basic/、/x/premium/、/x/premium-plus/（以及以后任何当天没读到价格的档位页、产品页）
  - 改了什么：技术修复。`site_src/generate.py` 新增 `with_recent_plans`：某个档位当天的 App Store 价格没读到时，用 7 天内最近一次读到的本地标价（按当日汇率折算）继续生成页面，页面上的「更新于 / 截至」和标题日期写那次读到的日期。改前：data/daily 里整款产品隔几天就缺一天（12-05 缺 X、12-06 缺 Perplexity、12-08 缺 ChatGPT、12-10 缺 Perplexity、12-11 起一直缺 X），缺的那天这些页面直接不生成，sitemap 里也消失 → 改后：页面一直在，站内 76 条指向 /x/ 档位页的链接不再 404（构建后全站内链检查 0 个断链）
  - 为什么：Cloudflare 每天 404 从 12-07 的 90 次涨到 12-08 起每天 1848–2342 次；/x/premium/ 原本「已提交并编入索引」，本周 inspection 已查不到（不在 sitemap 里）；/ai-pricing/、/ai-pricing/cursor/、/gift-cards/apple/id/ 从「已发现」退回「Google 不知道这个网址」
  - 改前基线：/x/premium/ 28 天点击 0、曝光 13、平均排名 5.5；/x/premium-basic/ 点击 2、曝光 7、平均排名 6.6；/x/premium-plus/ 点击 0、曝光 5、平均排名 6.0
- 页面：全站 sitemap（/about/、/guides/、/merchant/join/ 等正文不变的页）
  - 改了什么：技术修复。`_content_hash` 再去掉两样：导航栏「优惠 N」角标（每页都有，优惠一开一关就变）和教程署名行里的「（今日 2026年12月14日）」。同时认旧算法的哈希，换算法这天不会把所有 lastmod 一次性跳到今天。改前：用 12-13 和 12-14 的数据分别构建，/about/、/guides/、/merchant/join/ 正文只差这两处，lastmod 仍天天变（data/lastmod.json 119 条里 87 条 = 今天）→ 改后：这些页的 lastmod 只在正文真变时才动；带价格的页仍按真实变化更新
  - 为什么：上周的修复后 lastmod 还是天天等于今天，Google 会不信任 sitemap 的 lastmod
  - 改前基线：/about/ 28 天点击 0、曝光 2、平均排名 2.5；/guides/ 点击 0、曝光 44、平均排名 4.0
- 页面：/gift-cards/apple/tr/
  - 改了什么：标题 / 描述。改前「土耳其区 App Store 礼品卡哪里买最便宜？3 家平台报价对比（日期）」→ 改后「土区 Apple 礼品卡哪里买最便宜？支付宝可买，3 家平台报价对比（日期）」；描述改为「今日最低 … （比面值 …）。支持支付宝：…。附土区 Apple ID 充值后订阅 ChatGPT、Claude、Gemini 的实付价格」（支付宝一项按 PAY 表自动判断，没有支持的平台就不写）
  - 为什么：28 天曝光 30、点击 0，平均排名 2.5（同排名正常 10% 以上）。联想词里用户说「土区apple礼品卡」「土区appleid礼品卡」「土区apple id充值」，旧标题是「土耳其区 App Store」。同样的改法 11-30 用在 /gift-cards/apple/us/ 后，必应全站点击从 12-05 前每天 0–6 涨到 12-09～12-11 每天 55–72，有记录的搜索词里点击最多的是「美区礼品卡」「苹果美区礼品卡」「apple礼品卡美国」
  - 改前基线：28 天点击 0、曝光 30、平均排名 2.5
- 复查：过去 4 周改过的页面，改前 28 天点击都 < 20（最高 3），不触发改回规则。Google 近 7 天全站只有 43 次曝光，11-30 / 12-07 改的页面改后曝光太少（kling +20、kimi +0、礼品卡教程 +0），还看不出效果

## 2026-12-07
- 页面：全站 sitemap（/about/、/guides/、各教程页等正文不变的页）
  - 改了什么：技术修复。`_content_hash` 再去掉两样每天都变、但不是正文的东西：`<meta property="article:modified_time">`（等于构建日期）和 /about/ 里汇率接口的 RFC 2822 时间戳（如「Sun, 06 Dec 2026 00:02:31 +0000」）。改前：data/lastmod.json 里 105 条全部是 2026-12-07，sitemap 101 条里 69 条 lastmod=今天、17 条=昨天 → 改后：/about/、/guides/、/guides/* 等正文没变的页 lastmod 不再每天跳（用前一天数据构建对比验证）；带价格、按日汇率折算的页面仍按真实变化更新
  - 为什么：上次（11-25）只去掉了 window.FX，lastmod 仍天天等于今天，Google 会不信任 sitemap 的 lastmod
  - 改前基线：/about/ 28 天点击 0、曝光 0、平均排名 —；/guides/ 点击 0、曝光 44、平均排名 4.0
- 页面：/guides/subscribe-with-gift-card/
  - 改了什么：标题 / 描述。改前「用 App Store 礼品卡订阅 ChatGPT Plus、Claude Pro、Gemini：iPhone 完整教程」→ 改后「用苹果礼品卡订阅 ChatGPT、Claude、Gemini 会员：买卡、兑换、续费教程（附各区实付价）」；描述改为先说「买哪个区、怎么兑换」，再说订阅、自动续费、取消和各区实付价
  - 为什么：28 天曝光 108、点击 2，点击率 1.9%，平均排名 5.8（同排名正常 3%–5%）。data/keywords 里用户的叫法是「苹果礼品卡」（「苹果礼品卡买claude」「chatgpt 苹果礼品卡」「gemini用苹果礼品卡订阅」「claude ios礼品卡自动续」），不是「App Store 礼品卡」；页面本身有各区实付价，旧标题没说
  - 改前基线：28 天点击 2、曝光 108、平均排名 5.8
- 页面：/guides/
  - 改了什么：标题 / 描述。改前「AI 会员低价订阅教程：低价区 Apple ID、礼品卡充值、风险须知」→ 改后「低价区 Apple ID 注册、苹果换区、礼品卡订阅 AI 会员教程」；描述点名土耳其 / 印尼 / 菲律宾区、换区、礼品卡购买兑换和锁区 / 封号风险（都是下面三篇教程已有的内容）
  - 为什么：28 天曝光 44、点击 0、平均排名 4.0（同排名正常 5% 以上）。联想词里「苹果换区」系列 12 个、「土区 / 土耳其 apple id 注册」系列 10 余个，旧标题没出现这些说法
  - 改前基线：28 天点击 0、曝光 44、平均排名 4.0
- 页面：/chatgpt/、/claude/、/google-ai/、/grok/、/perplexity/、/cursor/（产品总页）
  - 改了什么：内链。档位表后加一句链到对应官网价格页 /ai-pricing/<pid>/（x 没有官网价格页，不加）。上周只在档位页加了，产品总页没有
  - 为什么：/ai-pricing/gemini/ 28 天曝光 81，「gemini会员」「gemini 会员」「google gemini会员」排在 31–43 位，站内入链只有 3 条；/ai-pricing/cursor/ 仍是「已发现 - 尚未编入」，入链 4 条
  - 改前基线：/ai-pricing/gemini/ 28 天点击 2、曝光 81、平均排名 18.2；/ai-pricing/cursor/ 点击 0、曝光 0、未编入
- 页面：各档位页（/chatgpt/plus/、/claude/pro/、/google-ai/pro/ 等 20 个有「用礼品卡订阅要花多少」区块的页）
  - 改了什么：内链。该区块说明后加「买卡、兑换、在 App 里订阅的步骤见礼品卡订阅教程」，链到 /guides/subscribe-with-gift-card/（改前教程页站内入链 8 条，档位页一条都没有）
  - 为什么：「chatgpt plus 苹果礼品卡充值」「claude礼品卡渠道」「gemini用苹果礼品卡订阅」等词落在档位页 / 礼品卡页，档位页只给价格不给步骤
  - 改前基线：/guides/subscribe-with-gift-card/ 28 天点击 2、曝光 108、平均排名 5.8
- 复查：过去 4 周改过的页面，改前 28 天点击都 < 20（最高 3），不触发改回规则；上周改的 kling / 美区礼品卡页曝光 +69 / +38，点击仍为 0，Google 数据晚两天，下周再看

## 2026-11-30
- 页面：/deals/google-ai-black-friday-2026/
  - 改了什么：标题 / 描述（活动进行中才生效，结束后自动回到原标题）。改前「Google AI Plus / Pro 黑五最高 5 折（订阅会员抢先）（2026年11月20日）」→ 改后「Google AI Pro / Plus 黑五最高 5 折：11 月 27 日起非订阅用户也能买，怎么参加」；描述改成先说谁能参加、怎么进、预计何时结束（事实都取自 data/deals 该活动文件的 eligibility / how / end）
  - 为什么：28 天曝光 690、点击 3，点击率 0.4%，平均排名 6.7（同排名正常 3% 以上）。旧标题还停在「订阅会员抢先」阶段，大多数搜「谷歌黑色星期五 / 黑五 google ai pro」的人是非订阅用户，看标题以为与自己无关
  - 改前基线：28 天点击 3、曝光 690、平均排名 6.7
- 页面：/deals/
  - 改了什么：标题 / 描述。改前「AI 会员优惠：ChatGPT、Claude、Gemini、Midjourney、可灵等限时折扣」→ 改后「AI 会员优惠（日期）：N 个正在进行的折扣，Google AI、Grok… 等」；描述改成列出前 3 条正在进行的具体优惠（每天按 data 自动生成）
  - 为什么：28 天曝光 201、点击 0、平均排名 5.2。旧标题列的产品和当前实际有优惠的产品对不上，也没说有几条
  - 改前基线：28 天点击 0、曝光 201、平均排名 5.2
- 页面：/ai-pricing/kling/、/ai-pricing/kimi/（试点，`PRICE_IN_TITLE`）
  - 改了什么：标题。改前「可灵 Kling 会员多少钱？官网价格和优惠（日期）」→ 改后「可灵 Kling 会员多少钱？Standard $8.80/月起，首3月享35%折扣（日期）」；Kimi →「Kimi 会员多少钱？Plus $19/月起，年付 $180（日期）」（价格取自 data/pricing/latest.json，每天自动更新）
  - 为什么：kling 28 天曝光 121、kimi 114，排名都在 4.7，点击都是 0。标题只问不答，用户看不到价格就不点。先改两页，2 周后点击率上来再推到其他 /ai-pricing/ 页
  - 改前基线：kling 28 天点击 0、曝光 121、平均排名 4.7；kimi 点击 0、曝光 114、平均排名 4.7
- 页面：/gift-cards/apple/us/
  - 改了什么：标题 / 描述。改前「美国区 App Store 礼品卡哪里买最便宜？4 家平台报价对比」→ 改后「美区 Apple 礼品卡哪里买最便宜？支付宝可买，4 家平台报价对比」；描述加上支持支付宝的平台
  - 为什么：28 天曝光 88、点击 0、平均排名 4.7；带来曝光的词是「美区apple礼品卡购买」「美區禮品卡」「apple 美 区 礼品 卡 购买」，用户用的是「美区 / Apple」，且最关心能不能用支付宝付
  - 改前基线：28 天点击 0、曝光 88、平均排名 4.7
- 页面：/（首页）
  - 改了什么：内链。价格总表下加一行「按产品看各档位最便宜的地区」，链到 /chatgpt/、/claude/、/google-ai/、/grok/、/x/、/perplexity/、/cursor/ 七个产品页（改前首页只链档位页，不链产品页）
  - 为什么：/chatgpt/ 和 /x/ 是「已发现 - 尚未编入」，/x/ 站内入链只有 4 条（全是自己的档位页）；「各区gpt价格」这类词落到了 /chatgpt/go/ 而不是产品总页
  - 改前基线：首页 28 天点击 0、曝光 4、平均排名 8；/chatgpt/ 和 /x/ 无曝光

## 2026-11-25
- 页面：全站（sitemap 里 74 个网址）
  - 改了什么：技术修复。`site_src/generate.py` 的 `_content_hash` 不再把每页 `<head>` 里的 `window.FX` 当日汇率脚本算进正文哈希（改前：汇率一变，全站哈希都变 → 改后：只有正文文字变了才变）
  - 为什么：`data/lastmod.json` 里 78 条的哈希全部是 2026-11-25，sitemap 74 条里 70 条 lastmod 是当天。`real_lastmod` 本来是「正文真变才动 lastmod」，被每天浮动的汇率打穿了；lastmod 天天等于今天，Google 会直接不用它
  - 改前基线：/about/ 28 天点击 0、曝光 0、平均排名 —（该页无曝光，但 lastmod 每天在跳）
- 页面：/ai-pricing/chatgpt/、/ai-pricing/claude/、/ai-pricing/gemini/、/ai-pricing/grok/、/ai-pricing/perplexity/、/ai-pricing/cursor/
  - 改了什么：内链。价格表后新增「同一产品的 App Store 各地区价格」区块 → 链到 /{产品}/ 和该产品各档位页（共 6 个产品、22 个档位页；其余 15 个 pid 没有对应地区页，不生成空链接）
  - 为什么：/ai-pricing/claude/ 是「URL is unknown to Google」、入链只有 1 条；/ai-pricing/cursor/ 是「已抓取 - 尚未编入」、入链 1 条。这些页此前只有页脚一条入链，而对应的地区页（/claude/ 已编入 9 条入链、/claude/pro/ 16 条）根本不知道它们存在
  - 改前基线：/ai-pricing/claude/ 28 天点击 0、曝光 0、平均排名 —（未被 Google 发现）
- 页面：/chatgpt/{go,plus,pro-100,pro-200,pro-500}/、/claude/{pro,max,ultra}/、/google-ai/{pro,ultra}/、/grok/{supergrok,supergrok-lite,supergrok-plus,supergrok-heavy}/、/perplexity/{pro,max}/、/cursor/{pro,pro-plus,ultra}/
  - 改了什么：内链。在「官网和 App Store 哪个便宜」表后加一句，指向对应官网价格页 /ai-pricing/<pid>/（x 没有官网价格页，不加）
  - 为什么：两套页面回答同一条「X 会员多少钱」，原本只通过页脚互通；这些档位页已编入（16 条入链）且有曝光（/claude/pro/ 曝光 1、排名 9），可以把权重和抓取带过去
  - 改前基线：/claude/pro/ 28 天点击 0、曝光 1、平均排名 9
- 页面：/ai-pricing/
  - 改了什么：描述 23 字 → 88 字（改前「每天自动更新的 AI 会员官网价格和限时优惠。」→ 改后写明覆盖的产品、按年付折扣，以及和 App Store 地区价的关系）
  - 为什么：23 字的描述在结果里约等于没有；同族页面（/ai-pricing/chatgpt/ 等）都已编入，唯独总入口是「已发现 - 尚未编入」
  - 改前基线：/ai-pricing/ 28 天点击 0、曝光 0、平均排名 —

## 2026-11-23
- 起点：sitemap 75 个网址，Google 已编入 57 个；28 天曝光 32、点击 0、平均排名 7。（人工搭建托管，非自动改动）
