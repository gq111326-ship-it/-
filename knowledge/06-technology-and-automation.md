# 技术栈、Agent 探索与自动化规划

## 已明确使用或探索的工具与方向
- ChatGPT：策略、内容、项目拆解、商业流程、GitHub 协作。
- Grok Bot：用户希望作为另一个执行 Agent，与 ChatGPT 经 GitHub 私有仓库交换任务与结果。
- GitHub：仓库、脚本、协作工作流、问题追踪；尝试安装过 `simon-skills` 与 `whiteboard-video` 项目。
- Claude Opus 5.5：制作视频提示词、分镜、MG 动画规划。
- Node.js、npm、FFmpeg、Codex CLI：视频/自动化项目的技术环境需求历史上被讨论过，**不代表每个环境都已装好**。
- ComfyUI：希望学习安装或建立工作流。
- TTS：豆包 TTS 实际使用；ElevenLabs 为历史计划；语音克隆工具方向包括 cozyvoice（需遵守声音授权）。
- 本地 AI：Ollama、macOS、WhatsApp 普通号客服自动回复探索；当时明确普通号非官方 Business API，不能当作已部署官方集成。
- X 数据、视频发布、小红书自动发布、微信／Siri 调用 AI：都有过想法，需先验证平台权限、API 与政策。

## 希望实现的 Agent 系统
- 国内可用、可稳定调用大模型的 Agent。
- 企业业务智能体：客户问答、预约/线索收集、多语言咨询、知识检索、自动回复。
- 内容制作 Agent：研究选题→核验事实→口播→脚本/分镜→AI 画面→审核→发布方案→复盘。
- GitHub 双 Agent：ChatGPT 写入 inbox；Grok Bot 按授权读取与执行；outbox 回传实际结果；ChatGPT 进行审阅。
- 单次任务流程 vs 自动触发不同：**当前 GitHub 项目是手动式、异步提交交换，并无已证明的实时后台监听服务。**
- 用户希望最终达到自动触发/持续协作；需要明确调度器或双方支持的 webhook/API/connector 才能真正自动运行。

## 当前已验证的 GitHub 桥状态（截至 2026-10-25）
- 私有仓库：`gq111326-ship-it/-`，当前 repo 名字恰好是 `-`。
- ChatGPT 通过 GitHub 连接器拥有读写该仓库权限，已发布规则、任务和校验脚本。
- 用户展示的 Grok Bot「连接应用」搜索 GitHub 的界面显示无匹配结果；**不能因此声称 Grok 已连接或有写入权限**。
- 已准备第一项 X 分析任务：`inbox/MAIYA-20261025-001.json`，结果位置 `outbox/MAIYA-20261025-001.json`。
- 在 Grok Bot 实际读写成功之前，任何“Bot 自动同步”只是目标，非既成事实。

## 设计与安全要求
- 不在仓库保存 Cookie、Token、API Key、密码、代理 IP、客户机密或个人敏感内容。
- 不允许绕过平台身份验证、版权保护、登录限制。
- 未经人工授权不得发布账号内容、发送 WhatsApp/X 私信、改账户设置、消费或删除。
- 优先 MVP：从最小可行场景验证，再逐步自动化。
