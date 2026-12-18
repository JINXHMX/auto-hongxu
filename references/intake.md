# Generation Intake | Default and Custom

## 1. Route the request

Apply this only to a new automotive copy-generation task, not to factual research, edits to an existing script, selected-item regeneration, or follow-ups in an active task.

- **Bare vehicle name only:** show a clear choice between 默认生成 and 自定义生成, then wait. Default means 5 copies / 20 seconds / 5 shots / hot + classic hybrid / 3-second 15-character presenter opening / integrated marketing / model-line entry price + flagship selling points / verified current price and offers / rotating CTA.
- **Explicit 默认生成 or direct request with enough settings:** skip the questionnaire and generate using supplied settings plus defaults.
- **Explicit 自定义生成:** start the guided custom questionnaire below. Do not begin by printing bare question headings. Every question must include selectable options and a clearly marked recommended default.
- **Poster/headline tasks:** two-line or three-line poster requests are independent tasks. Skip the voiceover questionnaire, opening lock and shot/duration questions.
- **Follow-up edits:** do not reopen the mode selector or repeat questions already answered in this active task.

Generation mode and creative mode are different:
- Generation mode answers: “默认生成还是自定义生成？”
- Creative mode answers: “本批文案采用哪一种创意来源/风格策略？”
Never conflate these two selectors.

## 2. Interaction rules: native UI first, complete text fallback second

Use a structured user-question tool only if the current host actually exposes it and permits its use.

- **Codex:** use request_user_input only when it is actually available in the current session and permitted by the current collaboration mode. Ask 1–3 concise questions per call. Each question must have real options, short descriptions and the recommended default. Do not assume the tool exists merely because the Skill mentions it.
- **WorkBuddy:** use its actual exposed question tool and schema if available. Do not invent tool names or parameters.
- **Other hosts:** use the actual native selector if provided and permitted.

### Mandatory text fallback

If no native question tool is available, use a compact numbered menu with explicit options. This is a hard requirement, not a stylistic preference.

**Never output only naked prompts such as:**
- “本次生成多少条文案？”
- “视频时长与分镜数量？”
- “选择创作模式”
- “请确认以上自定义参数”

Those lines are incomplete unless accompanied by options and recommended defaults.

For every question:
1. Show concrete options, not just the field name.
2. Mark the default clearly, e.g. “推荐默认”.
3. Allow custom/free-text answers.
4. Tell the user they may answer only the fields they want to change.
5. Unanswered optional fields inherit defaults; do not ask them to confirm defaults.
6. Never say “请确认以上参数” before the user has actually supplied the requested values.
7. Do not claim that a popup or interactive form appeared when only text was shown.

## 3. Guided custom questionnaire

Ask in short stages, no more than 3 fields in one interaction. If the user supplies several or all settings in one message, skip the corresponding stages. If the user answers only some fields, retain those answers and fill unanswered optional fields from the defaults after the final stage. Do not ask the same field twice.

### Stage 1 — batch size and structure

Show all three questions with options:

1. **文案数量：** 3条 / **5条（推荐默认）** / 10条 / 自定义数量。
2. **单条视频时长：** 15秒 / **20秒（推荐默认）** / 30秒 / 自定义时长。
3. **分镜数量：** 3镜 / **5镜（推荐默认）** / 6镜 / 自定义数量。

Example reply: “5条、20秒、5镜”。If the user replies “默认” or leaves any of these blank, use the recommended value for that field.

### Stage 2 — creative mode, presenter opening and marketing direction

After Stage 1 is answered (or defaults are accepted), ask:

1. **创作模式：**
   - A. **热点＋经典混合（推荐默认）**：近期热点创意与成熟营销结构结合。
   - B. 最新热点优先：重点研究最近7天，必要时扩展至30天。
   - C. 经典创作结构：悬念、冲突、反转、痛点、对比、第一人称等成熟方法。
   - D. 自主选择实时风格：先联网研究，再展示当期风格候选供多选。
   - E. 参考视频仿拍：分析用户提供的视频/链接，提炼结构后原创改编。
2. **真人开头时长：** 2秒 / **3秒（推荐默认）** / 4秒 / 自定义。默认3秒对应15个正文字符；按约5个正文字符/秒换算，用户明确指定开头字数时以字数为准。
3. **营销方向：** **综合营销（推荐默认）** / 政策促销 / 剧情对话 / 用户自定义。

Example reply: “A、3秒、综合营销”。Do not treat creative mode as the same thing as marketing direction.

### Stage 3 — conversion and optional region

Ask only if these settings have not already been supplied:

1. **结尾引流方式：** **多渠道轮换（推荐默认）** / 直播间 / 头像私信 / 左下角链接 / 到店试驾 / 不需要CTA。
2. **价格政策：** **联网研究最新适用售价及权益（推荐默认）** / 不写价格 / 仅使用我提供的政策。
3. **投放地域（可选）：** 输入城市/地区；留空表示不指定地域，不得自行猜测。

The default vehicle scope is the full model line: independently verify the entry starting price and the highest on-sale trim's selling points, without implying flagship equipment is included in the entry price. Output defaults to clean copyable text blocks; detailed storyboard is generated only when requested.

### Partial answers and completion

- The user can answer any subset, e.g. “10条，其余默认”. Keep 10 and fill the rest with defaults.
- Do not ask for confirmation of a settings summary. Once all requested answers are collected, or the user accepts defaults, proceed directly to research and generation.
- Ask one concise clarifying question only if two explicit settings conflict or an essential fact such as vehicle identity is ambiguous.
- If the user says “直接按默认生成”, stop the questionnaire and generate immediately.

## 4. Live-style selection and reference-video handling

- If the user chooses creative mode D (自主选择实时风格), first research current public trends. Then show 5–8 dynamic style candidates with the source link, publication date and evidence grade (hot trend / rising style / observation sample / classic structure). Wait for the user's selection before generating.
- Never present a static style list as if it were the result of live research.
- If the user chooses E (参考视频仿拍) but has not provided a link or file, ask for that one missing source. Analyse only accessible or supplied material; abstract the hook, narrative structure, rhythm and shot logic, then write original automotive copy.
- If no trend source can be accessed, state the limitation and use proven classic structures. Do not pretend to have checked current viral videos.

## 5. Existing preferences and output

Merge instructions in this order: explicit current-turn instructions > questionnaire answers > active-task answers > defaults. Default values:
- 5 copies, 20 seconds, 5 shots.
- Hot + classic hybrid.
- Presenter opening: 3 seconds / 15 body characters, equal length across the batch.
- Integrated marketing.
- Full model-line scope: entry starting price + verified flagship selling points, with accurate scope.
- Current price/policy research enabled.
- Multi-channel CTA rotation.
- No assumed campaign region.
- Copyable plain-text blocks.

A revision or selected-item regeneration preserves active settings and does not reopen the questionnaire. Do not show intake metadata inside final copy blocks.
