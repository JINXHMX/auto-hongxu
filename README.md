# Auto Hongxu | 汽车文案智能体

**V1.4.2** · [![skills.sh](https://skills.sh/b/JINXHMX/auto-hongxu)](https://skills.sh/JINXHMX/auto-hongxu)

面向汽车短视频创作者、4S店及经销商的 AI Skill，提供车型研究、卖点提炼、营销文案与拍摄脚本生成。

## 核心功能

- 联网核查车型配置、售价及购车权益，按车型定位提炼核心卖点。
- 支持综合营销口播、政策促销、剧情对白、详细拍摄分镜与两段式大字报。
- 支持批量差异化创作、自定义生成、多渠道引流及字数校验。
- 默认5条、20秒、5镜，单条95–105个正文字符（目标100字）（含引流，不计标点和空白）；30秒145–155字；支持自定义字数和地域。
- 每条独立纯文本代码块，一镜一行，末镜独立引流，便于复制使用。

## 安装与更新

在支持 Skills CLI 的终端中执行：

```bash
npx skills add JINXHMX/auto-hongxu
```

更新已安装的 Skills：

```bash
npx skills update
```

其他使用方式：

- 手动导入：[下载skill.zip](./skill.zip)。
- 联网调用：[读取 ONLINE.md](https://raw.githubusercontent.com/JINXHMX/auto-hongxu/main/ONLINE.md)，再提交文案任务。

源码、在线版与手动安装包已同步 V1.4.2。原生问答、联网与安装方式取决于客户端支持情况；实际客户端生成及配音效果待人工测试。

## 快速使用

```text
$auto-hongxu 别克君越 默认生成
$auto-hongxu 别克君越 自定义生成
```

自定义支持文案数量、时长、分镜、字数、投放地域、类型、车型范围、卖点、价格政策、引流渠道、风格及输出格式。已提供完整参数时可直接生成。

## 说明

本项目由用户的 AI 客户端执行研究与生成，无需配置发布者的 API Key。投放前请人工核对实际车型版本、配置和优惠条件。

[版本记录](./CHANGELOG.md) · [Skills CLI 文档](https://github.com/vercel-labs/skills)
