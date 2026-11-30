# SEO 改动记录

每周 SEO 托管任务每做一处改动，就在最上面加一条。改回去的也记一条。

格式：
## YYYY-MM-DD
- 页面：/path/
  - 改了什么：标题 / 描述 / 内链 / 新页面 / 技术修复（写清改前 → 改后）
  - 为什么：依据的数据（曝光、点击率、排名、索引状态，取自 data/seo/<date>.json）
  - 改前基线：28 天点击 X、曝光 Y、平均排名 Z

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
