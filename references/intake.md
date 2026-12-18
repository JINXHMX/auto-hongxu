# Generation Intake | Default and Custom

## 1. Route the request

Apply this only to new automotive copy-generation batches, not factual research, critiques, modifications of existing copy, selected-item regeneration, or a user who already chose a mode in the active task.

- Explicit poster/headline requests (大字报、两段式、三段式) are standalone visual-copy tasks: skip the default/custom voiceover gate. Use copy-formats.md section 5, default to two lines and five variants if unspecified; three-line requests retain audience + whole-vehicle starting price + concrete offer. Do not ask duration, shots or voiceover length. If the user requests custom poster settings, ask only unresolved essential fields (line format, count, audience/region, price/offer if needed); fill optional fields from defaults.

- Bare model name or equivalent model-only invocation: offer one choice between 默认生成 and 自定义生成. Wait before research. 默认生成 preview: 5 copies / 20 seconds / 5 lines / 95–105 characters / integrated marketing / entry starting price and flagship features / varied CTA. 自定义生成 opens only missing preference questions.
- Explicit default/direct/skip or a request already specifying substantive generation settings: skip the mode gate, respect explicit fields, fill the remaining optional fields from defaults. A user can say "$auto-hongxu <model> 默认生成" for immediate execution.
- Explicit custom mode or a request for a questionnaire: skip the first selector and ask only unanswered settings. If custom settings are already complete, proceed directly.
- A follow-up such as "regenerate number 2" or "change to live-room CTA" preserves the active settings and never reopens the mode gate unless the user requests a new setup.

## 2. Native interface and fallback

Use a host-provided structured user-question tool only when it is actually available in the current turn and allowed by host instructions. This Skill does not install tools or create a custom modal. It defines the requested interaction.

- WorkBuddy: prefer the native question selector when exposed. WorkBuddy Enterprise SDK documents `AskUserQuestion` with questions, headers, options (label/description) and multiSelect. Use the actual exposed tool schema, not a fabricated call or hardcoded SDK invocation. Desktop availability depends on client version, model and mode. See https://www.codebuddy.cn/docs/workbuddy/Changelog and https://cloud.tencent.cn/document/product/1831/137037.
- Codex: prefer `request_user_input` only when exposed and permitted in the current collaboration mode. Follow the tool's schema, typically 1-3 short questions per call and 2-3 mutually exclusive options each; the client may supply free-form Other. Never switch collaboration mode or modify client config on behalf of the user just to show a selector.
- ChatGPT and other hosts: use a native choice/input interface if supplied and allowed. Otherwise use short text choices, e.g. A. 默认生成 / B. 自定义生成, and wait for the user's reply. If host instructions prohibit textual multiple-choice lists, ask one concise natural-language question instead.
- Never simulate a real tool call with a code block or claim a popup was displayed merely because instructions exist. A user who cancels the task should not receive a generated batch; a user who chooses skip/default gets defaults. If the native tool fails, fall back once to text instead of repeatedly invoking it. Respect the host's handling of unanswered optional questions.

## 3. Custom questionnaire

Ask in the user's language. Only ask fields not yet resolved. Group compatible questions (up to the tool's actual limit, preferably 2-3 per interaction); offer recommended defaults and free text where supported. No mandatory questionnaire for a user who chooses default. After answers are collected, fill skipped optional fields from defaults and generate without a redundant confirmation. Do not ask the user for technical field names.

| Setting | Default | Suggested options / input |
|---|---|---|
| copy_type | Integrated marketing | Integrated marketing; offer-led marketing; scenario/dialogue; two-line poster; three-line poster; user-defined |
| count | 5 | 3; 5; 10; custom integer |
| duration_seconds | 20 | 15; 20; 30; custom positive seconds |
| shot_count | 5 | 3; 5; 6; custom positive integer |
| target_chars | duration × 5, about ±5 | 20 seconds: 95–105; 30 seconds: 145–155; approximate or exact custom count |
| campaign_region | None | City/region explicitly provided for the campaign; optional, never guessed |
| emphasis | Multiple selling points | Integrated; user-selected configuration themes; offer-focused |
| vehicle_scope | Model line | Entry starting price + flagship features; specific trim (ask for name if needed) |
| price_policy | Verified applicable starting price and offers | Include verified price/offers; omit price; user-provided price/offer and eligibility |
| cta | Rotate channels | Rotate; live room; avatar DM; bottom-left link; showroom/test drive; no CTA |
| creative_mode | Hot + classic hybrid | Hybrid (default); latest trends first; classic structures; user-select from live trend styles; adapt a reference video |
| style | Automatically diversified, brand-fit styles | User-selected one or more styles; short/direct; high-energy; conversational; suspense; reversal; interview; first-person; user-defined |
| opening_duration_seconds | 3 | 2; 3; 4; custom positive seconds |
| opening_chars | round(opening seconds × 5); default 15 | Exact custom positive character count; explicit character count overrides derived count |
| video_format | Presenter opening + voiceover/material montage + presenter CTA | Keep default; user-defined production structure |
| output_format | One copyable text block per script | Plain blocks; detailed storyboard if explicitly requested; poster text |

默认创作模式为热点＋经典混合，不增加不必要的问答；用户进入自定义生成或明确要求选择创作模式时，提供 creative_mode 选择。自主选择风格必须先完成趋势扫描，再展示动态风格清单并等待用户选一种或多种。参考视频仿拍只分析用户提供且可访问的素材。默认开头真人出镜3秒、15个正文字符；用户自定义开头时长后按约5字符/秒计算字数，用户明确指定字数时以字数为准；同一批次开头必须严格等长。Group compatible questions; only ask unanswered preferences. If a poster type is selected, switch to poster-specific settings and omit voiceover duration, shots, target_chars, opening duration/characters and CTA defaults. For voiceover, quantity, total duration, shots and creative mode first; opening duration/characters, price/feature scope and CTA next if needed. Region and target count are optional: no region means non-local hook; no target means duration×5, about ±5. Explicit inputs skip redundant questions. Price and configuration tracks remain independent; a named trim narrows facts, omitting price does not remove CTA.

## 3.1 创作模式选项

- **热点＋经典混合（默认）**：5条时约2条热点启发、2条经典结构、1条品牌/车型最佳适配；按证据质量动态调整。
- **最新热点优先**：优先最近7天，不足扩展30天；只用证据充分、适合汽车营销的风格。
- **经典创作结构**：悬念、冲突、反转、痛点、对比、第一人称观察等成熟方式，不称为实时热点。
- **自主选择风格**：先研究并展示5–8个当期风格候选，列明来源、发布时间和证据等级；用户可多选并分配给不同文案。
- **参考视频仿拍**：分析用户提供的视频或可访问链接，抽取结构、节奏和镜头机制，原创汽车文案。

如果用户选择“自主选择风格”，不得在趋势研究前要求其从静态模板中选择。用户可说“创作模式：最新热点优先”“创作模式：自主选择风格”等直接指定；已明确的模式无需重复询问。

## 4. Effective request

Merge explicit user instructions > questionnaire answers > existing applicable preferences > defaults. Store the resulting settings only in the active task context. Proceed with research, fact pack, copy and quality checks from SKILL.md. Verify numbers, price eligibility and trim scope, then produce the requested number of clean copy blocks. If the user selects custom details conflicting with one another, ask only the one necessary clarifying question. Do not show questionnaire metadata, result schema, setting summary or technical logs inside the final copy blocks.


## 5. 数据整合策略：车系综合感知 (Model-line Aggregation)
在提取和整理事实包时，必须建立“车系整体价值”的认知框架：
- 独立核验车系入门起售价和最高在售配置、车系最高指标，保留内部版本及来源对应；合并为车系级营销素材库，不合并为虚构车辆。
- 依据车型、受众和主推政策动态排序HIGH/MEDIUM/LOW，优先高转化卖点；边缘参数不为凑字数使用，但商用车装载、经济车型用车成本等相关事实可作为核心卖点。
- 不罗列配置等级；按 marketing-conversion.md 统一表达真实车系范围，不遗漏实际高阶卖点，不夸大起售价对应配置。