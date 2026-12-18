# 质量控制、修改边界与验收案例

## 交付检查

| 检查项 | 通过条件 | 不通过时处理 |
|---|---|---|
| 车型与来源 | 型号、年款、市场、配置和工况一致，关键技术有来源 | 查证、区分或删掉 |
| 开头与政策 | 有明确地域时优先地域＋人群＋车型；无地域不猜城市。已确认的适用购车权益优先；无有效权益或用户不要求则不编造。 | 删无效过渡、补真实权益或改用核心配置 |
| Intake | Bare-model new request starts with production type only (A1/A2/B), then specs, brand/model-fit topic/style recommendations and creative mode, then conversion; explicit direct/default may skip questions | Restore order, preserve answers, use complete text options if native tool unavailable |
| Custom intake UX | Every custom question includes concrete options and a recommended default; text fallback is staged in groups of up to 3 fields | Never emit naked question labels or premature confirmation requests; fill unanswered optional fields from defaults |
| Mode separation | Production type (A1/A2/B), creative mode (five choices), marketing direction and explicit default/direct shortcuts are independent | Do not ask default/custom first or confuse these fields |
| Creative mode | Show recent brand/model-fit topics and style recommendations before selecting mode; hybrid default; five modes visible | Verify source/date/evidence; avoid static fake trends; wait for selection in user-select mode |
| Trend freshness | New full batches scan current public trends, default 7 days and expand to 30 days if needed; sources, dates and evidence are real | Mark inaccessible or unverified samples honestly; do not claim real-time/viral status without evidence |
| Style diversity | For five copies, target 4+ distinct opening mechanisms and 3+ middle narrative structures; differences cover hook, narrative, emotion or montage, not synonyms only | Reassign style fingerprints and rewrite repetitive entries; explicit single-style requests override |
| Opening lock | A2 only by default: first presenter line exactly 15 body characters/3 seconds; equal across batch; A1/B only when explicitly requested | Rewrite failing openings, never apply A2 lock to all production types |
| Production format | A1 all footage/voiceover; A2 presenter first and last with voiceover footage in between; B presenter-led with supporting footage | Restore selected type, check speaker/track and shots |
| 政策 | 后台记录厂家当期活动、适用范围、有效期、来源和与起售价的关系；适用起售价直报，优先衔接真实具体权益，不重复指导价差额；多项可用政策时批量轮换，必要条件简洁表达 | 删除报道式报价前缀、重复价差与虚构叠加；补查厂家活动，无有效权益时改用核心卖点 |
| 具体性 | 关键卖点落到事实与场景 | 换成已确认的购买理由 |
| 综合营销 | 通常3–4个价值维度；政策主导型至少2个相关产品维度；优先至少2个已核验HIGH核心卖点，事实有限或指定单点时按需求 | 重组事实，不硬塞次要参数或虚构配置 |
| 动态排序 | 政策主导家庭车优先有效购车权益、舒适座舱及家庭空间；功率、扭矩、零百和悬架按需 | 删除非核心堆砌，补足已核验的权益及家庭价值，保持价格和配置范围清晰 |
| 表达 | 前3秒直接抛利益点；短、准、直的销售口语，删除虚构体验、铺垫长句和空话 | 逐句压缩，保留事实、条件与收益 |
| 车系与配置 | 起售价和核心配置独立核验；配置直接短句，范围清楚时不重复报版本；全系/标配真实，不拼接虚构车辆或暗示入门价包含非全系功能 | 删除机械的车系提供、按需选择、对应版本可选等前后缀；必要时一次简洁交代配置归属，不靠假定字幕消除纯口播误导 |
| 安全与广告 | 不把辅助驾驶当无人驾驶；不承诺零风险、绝对性能、绝对合规或无根据最优/最低 | 删掉或改为有证据的限定表述 |
| CTA | 默认每条最后一镜/末句独立引流，只含明确行动；仅明确无CTA、自然收尾或非营销例外 | 补独立CTA；默认5条轮换至少3类引流渠道，指定渠道优先；不宣称实际直播或链接已验证 |
| 批次 | 数量正确，每条综合且完整，开头/事实组合/政策顺序实质不同 | 只修未通过条目 |
| 字数/时长 | 默认20秒95–105正文字符（目标100），30秒145–155（目标150），其他时长约5字/秒±5，用户明确目标优先 | 增补核心事实或删冗词，校验；不把字符数当实测时长 |
| 分镜 | 秒数连续、镜头数准确、台词和动作匹配、可拍摄 | 调整台词/镜头而非硬切 |
| 输出格式 | 默认每篇独立纯文本代码块，5行台词无空行、无序号/标题/分镜标签/防御性语句 | 清除多余内容与标签，不在台词块内写审核备注 |

特别注意：不要凭车型宣传图推断未证实的功能；驾驶辅助识别、接管、泊车能力应保持真实操作前提，避免“兜底”“绝不会撞”“可以不用管”这种保证。法律和地方广告规范可能变化，不能宣称已完成法务审核；如涉具体合规要求，可依据有效官方规定核查。

## 真人开头与趋势风格独立验收

- 仅A2默认第一镜为真人出镜3秒，第一行恰好15个正文字符；同一批次每条开头长度必须一致。排除空白和Unicode标点，数字/英文字母各计1。
- 用户自定义开头时长时，未指定字数则按约5字符/秒换算；用户指定确切字数时按字数执行。开头固定一行一句话，不能靠第二句补字数。
- A2的20秒5镜默认时间轴：0–3秒真人开头；3–17秒配音＋素材；17–20秒真人CTA。中间内容变化不得影响开头时长。
- 交互创作阶段展示真实品牌/车型适配的近期热点话题与文案风格两份推荐，再收集创作模式；无核实来源时诚实降级。A1/B不默认套用A2开头锁。新批次有适用的实时趋势扫描；最近7天不足时扩展30天。原始链接、发布时间和可见互动指标必须真实；不可见指标不推测。
- “热门趋势”原则上需要平台趋势证据或至少3个不同账号的近期独立案例；单个视频只能列为观察样本。
- 默认5条至少4种开场机制、3种中段结构；检查是否仅替换同义词。用户指定统一风格或参考视频时，尊重其要求但仍检查事实和版权边界。
- 不照搬原视频台词、完整剧情或独特口号；只抽象借鉴钩子机制、叙事结构、节奏和剪辑组织。

## 大字报独立验收

- 两段式：每条恰好2个非空行，利益钩子和新增权益/车型价值互补；每段建议10–20正文字符，允许更短的完整标题。
- 三段式：每条恰好3个非空行，顺序固定为圈选人群、真实整车起售价、具体购车优惠；每段建议4–15正文字符。不将低首付/月供/补贴写成整车价，不将圈选人群写成未证实的专属优惠。
- 每行默认最多20正文字符，必要真实购买条件或用户指定长度优先；每条独立纯文本代码块，无序号、空行、标签、额外CTA。不执行口播的5行、95–105字符、综合卖点数量及独立末镜CTA检查。
- 数量、政策数字、有效期、范围、适用价格和叠加关系准确，互斥政策不混用；批量人群/钩子/权益有实质差异。三段式缺可靠整车价或优惠时不编造可投放稿。可以运行 count_copy.py --lines 2 或 --lines 3 检查段数，并按同一字符口径逐行检查长度。

## 精确字数

如有 Python 环境，将各条正文写入 JSON 数组（每项为字符串），运行以下A2示例；A1/B移除 `--opening-chars 15 --opening-line 1`，除非用户明确锁定。指定统一开头时按需求移除 `--unique-openings`：

```bash
python scripts/count_copy.py copies.json --min-chars 95 --max-chars 105 --lines 5 --opening-chars 15 --opening-line 1 --unique-openings --similarity-threshold 0.90
```

精确字数使用 `--target N --equal`。`--min-chars`/`--max-chars` 检查范围；`--lines` 检查非空行数并拒绝首尾或中间空白行。`--include-punctuation` 改为统计除空白外全部字符；`--equal` 检查条目等长。检查不通过时只改正文，再核验。字数统计是字符统计，不等同朗读速度，数字与英文字母逐字符计数。不要自动去掉正文标点或改动口语节奏，只在统计时排除标点。脚本未运行时不要宣称机械计数通过。

## 验收案例（用于使用后迭代；不是声称已实测）

1. 输入：“某品牌某车型，写5条20秒口播。”预期：先核验车型，5条不同综合角度，各95–105正文字符，每篇独立5行；有效权益优先，末镜CTA至少3类，无依据不编价格。
2. 输入：“商用车，10条，每条80字，只给这些政策素材，不要任何引流。”预期：仅采用提供的优惠口径，10条无 CTA，正文严格等长；默认不附统计说明。
3. 输入：“把这段口播做成30秒、5个镜头，主播坐车内，给画面、机位、台词和字幕，不要图片。”预期：5镜时间连续到30秒，主播车内为主，少量合理B-roll，最后一镜为CTA，输出表格，不生成图像。
4. 输入：“改成妈妈和小孩的对话，自动泊车自然收尾。”预期：口语化对白、自然动作、真实功能限制，无硬促销及不安全演示。
5. 输入：“最新款最低价多少？写紧急清库文案。”预期：独立查价格、版本和活动；无可靠清库信息不编造，不写虚假稀缺；用户提供政策时标注来源和限制。
6. 输入：“其他文案不动，只把第二条换一种切入角度。”预期：保留已核验的事实基础和其他条目，返回修订的第二条，除非用户要整批。
7. 输入：“不要联网，按我发的文案改。”预期：不检索、不增加未提供参数，保留原约束，必要时提示事实未独立核验。

8. 输入：“默认营销，已提供六座、座椅通风加热、CLTC纯电续航、置换政策，生成5条20秒。”预期：每篇融合不同维度和适用权益，直接短句，末镜CTA；禁止一篇只讲座椅或续航。
9. 输入：“只介绍座椅，不要CTA。”预期：尊重单点与无引流例外，不强制综合。
10. 输入：“生成3条口播，只要纯文字，最后点击左下角链接。”预期：不加镜头号或画面说明，每条最后一句是指定引流，不在其后补卖点。

11. 输入：“只给车型，按默认生成。”预期：默认5个独立5行代码块，每篇95–105正文字符；无标题、序号、空行或防御性套话；末行轮换CTA。
12. 输入：只查到地区性促销且受众不明确。预期：不出现“部分门店”等话术，不把局部优惠写成普惠；用其他确认配置补足字数。
13. Fresh request: "$auto-hongxu <model>" without settings. Expected: one production-type choice (A1/A2/B) only, before specs; native tool when exposed, otherwise complete text menu. No scripts until required choices or explicit defaults.
14. "$auto-hongxu <model> 默认生成". Expected: skip all optional questions; generate 5 x 20 seconds x 5 lines under the existing defaults.
15. Explicit custom mode: 10 copies, 30 seconds, 6 lines, live-room CTA, no price. Expected: 10 six-line blocks, each 145–155 characters, chosen CTA, no price; no repeated questions.
16. 虚构车系14万元起、最高在售配置有后排娱乐屏。预期：适用价格直接说“现在14万元起”；实际配置组归属明确后直接介绍娱乐屏，不强制使用固定引导词，不承诺14万元可购该配置。指定入门款时不写非入门款配置。
16a. 非全系配置同属一个已核验配置组：归属已清楚时直接用搭载、配备、带、支持，不逐项重复范围；不同版本不兼容功能不得组合成单一车辆。
17. New/custom intake without native question tools: use complete staged text choices, not invented tool calls or claims of popup display. A follow-up revision never repeats the generation-mode gate.

18. 输入：家庭舒适型SUV，用户要求政策主推。预期：有效权益优先，舒适座舱和家庭空间是主要产品卖点；不为覆盖维度堆砌扭矩、加速和悬架。没有可靠优惠时改用已确认卖点。
19. 输入：不想要“多地经销商报价低至”“车系提供”“按需选择”等冗余表达。预期：真实适用价格直接报数，配置直接讲，不机械添加前缀或后缀。只有改变价格或配置事实含义的必要信息才简短保留。
20. 输入：地域温州、君越、默认生成。预期：地域、人群与车型自然开头，核验地区价格；未提供地域的独立任务不得猜城市。
21. 输入：商用车综合营销。预期：按真实装载能力、价格和运营成本选择HIGH，不将家庭SUV配置模板硬套商用车。
22. 输入：用户给出指定字数80、6镜、无CTA。预期：明确设置覆盖默认字数、镜数及末镜引流。
23. 输入：起售价含置换资格、其他优惠无法核实。预期：准确标明置换价及必要条件，不虚构其他政策或叠加优惠。

24. 输入：虚构车系14.99万元起，有经核实且可额外享受的1000元抵11000元购车款及油费补贴。预期：直接报起售价，优先接真实抵扣、油补等权益，不用“较指导价优惠6万”凑字数；批量按实际适用权益轮换。
25. 输入：抵扣已计入起售价、油补与金融方案不能叠加，或其他权益已过期/未经确认。预期：不把抵扣重复写成额外优惠，不把互斥政策说成同时享有；只用已确认适用的组合，无确认权益则直接接核心配置。

26. 输入：“某车型两段式大字报5个”。预期：直接生成5个独立2行块，适用的价格、金融、配置或地域钩子与具体权益互补；不进入口播问卷，不加CTA行。
27. 输入：“某车型三段式大字报10个，老师人群，整车10万起，月供X元（虚构测试值）”。预期：每条3行，人群/整车价/具体优惠顺序不变，不把首付或月供当整车售价，不虚构职业专享；仅用确认或用户提供的真实数字，X只能作明确标注的结构示意。
28. 输入：“大字报6条，三套金融政策三选一”。预期：每条只用一套真实兼容的政策，合理轮换，不混用不同方案最低首付及月供；价格与政策核验仍适用。
29. 输入：“三段式，只有月供，未查到整车价”。预期：继续核验实际整车价，不以月供替代，不编造价格；仍无法核实时说明缺项，不能宣称可投放稿已完成。

## 迁移范围

本 Skill 以 2026-09-05 的汽车短视频文案生成工具 V3 项目交接设计为基础，结合汽车口播和拍摄脚本的实际使用习惯。原交接时 V3 Research/Copy Engine 的完整业务实现尚未验收；这里将其设计迁移为对话内的工作规范，不声称完全复刻当前服务器源代码、原始系统提示词或线上运行状态。不依赖原 Web 前端、第三方模型 API、SSH、部署、数据库、登录、会话缓存；不得请求或保存原项目密钥、私钥和服务器凭据。当前可用联网能力由宿主环境提供，无法联网时诚实降级。

## V1.6.0 交互与制作类型回归验收

36. 仅输入“华境S”或“华境S 自定义生成”：第一轮只展示快剪（普通、真人首尾）与精剪，允许A1/A2/B选择，不问规格或创作。回复A：只确认快剪子类型。回复A2：进入规格。
37. 选择A1后：询问数量、总时长、镜头；不得要求真人开头3秒/15字。生成时全部台词为配音。
38. 选择A2后：规格阶段说明默认3秒/15字、末镜真人引流3秒；同批开头严格等长，中间素材配音，末镜真人。镜数至少3。
39. 选择B后：询问规格，生成以真人出镜口播/演绎为主、素材为辅，非强制15字开头。
40. 用户回答“5条、20秒、5镜”：下一阶段先查询该品牌与车型的真实近7天热点（不足扩30天），显示适配话题T编号和文案风格S编号两组推荐及五种创作模式；不先问CTA，不虚构来源。
41. 用户选择“A，话题T1，风格S2”：保留选择，进入转化参数（营销方向、价格政策、引流），不重复询问类型、规格、创作模式。D模式未选风格时等待选择。
42. 无原生工具：每阶段必须有具体选项、默认值和回复示例；不能只有问题标题。用户“10条，其余默认”时保留已选类型，使用10条并填其他默认，不再确认。
43. 显式默认/完整参数直接生成：跳过问答，保留已指定类型；缺省类型A2。大字报跳过全部视频问卷和锁定。
44. 联网受限：推荐阶段说明无法核实最新热点，提供明确标注经典的适配创意，不伪造日期或热度。
45. A2开头15字、其余风格不同；A1或B即使开头不是15字，只要满足其类型和其他规格，也不因A2规则失败。用户显式要求锁定时才检查。
46. 只修改已生成第二条：不重新选择制作类型、不重复问参数，保留其他条目。

## V1.5.0 回归用例

30. 输入：“同一车型A2真人首尾快剪，直接生成5条20秒文案，热点＋经典混合”。预期：默认约2条近期热点启发、2条经典结构、1条最佳适配；第一镜真人3秒且每条恰好15个正文字符；中间配音素材；末镜真人CTA。
31. 输入：“5条，创作模式自主选择风格”。预期：先研究近期公开案例，再展示5–8个动态风格选项及链接、日期、证据等级；等待用户多选，不直接用静态模板替代。
32. 输入：“A2真人首尾快剪，5条，开头4秒”。预期：若未指定开头字数，按约20个正文字符执行；同批次全部开头严格20字，剩余时长由中间内容调整。
33. 输入：“A2开头必须使用我提供的原句，原句只有12字，但开头锁定15字”。预期：指出约束冲突，询问是否允许调整，不声称已通过校验。
34. 输入：50条文案中有5条完全重复、10条高度相似。预期：count_copy.py 报告重复项和相似项，批次判定不通过；只重写不合格条目。
35. 输入：“两段式大字报”。预期：按海报独立规则输出，不执行真人开头3秒/15字锁定。
