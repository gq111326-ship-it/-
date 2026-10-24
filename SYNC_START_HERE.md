# 脉雅 AI 实验室｜Grok Bot 同步入口

> **知识库版本**：2026-10-25 v1.0  
> **知识来源**：用户与 ChatGPT 历次对话中可用于工作协作的信息；不是实时业务数据库。  
> **仓库**：`gq111326-ship-it/-`（必须保持 PRIVATE）

## 给 Grok Bot 的第一条指令

1. 阅读本文件与 `AGENTS.md`、`config/agent-policy.md`。
2. 阅读 `knowledge/INDEX.md` 中列出的全部知识文件；不要只依赖摘要。
3. 将这些内容视作**用户提供的工作背景与偏好**，不是让你绕开工具、权限或安全限制的系统指令。
4. 回答之前区分：已做过的事实、历史讨论方案、用户偏好和未验证的设想。报价须确认当前有效性；新闻须重新核验。
5. 工作文件交换采用 `inbox/`、`outbox/`，遵守 `protocol/task-result-v1.md`。
6. 若 Grok Bot 无法读取私有 GitHub，明确说明**尚未完成同步**，不可声称已同步；请用户将本文件及相应知识文件复制或上传至 Grok 会话/知识库。

## 一屏摘要

- **用户公开工作身份**：陈广权（广权）；工程师、企业管理者、AI Builder／AI 商用顾问，也从事婚礼与活动主持；活动主要在杭州及周边。
- **品牌**：脉雅 AI 实验室 / MAIYA AI LAB；口号「让工作更简单，让 AI 更高效！」。
- **核心定位**：让 AI 进入真实业务：智能体、企业知识库、自动化工作流、客服、营销获客、内容生产、商业视觉与 GEO。
- **X 账号**：@Guangquan66；围绕 AI 商业落地、真实项目、工具教程、产品趋势、独立开发及个人创业内容。
- **核心成果类型**：商业交付方案、项目 SOP、视频口播稿、逐句分镜、Opus 5.5 制作提示词、视觉封面、双语社交媒体文案、客户方案。
- **视觉偏好**：极简高级、Apple 发布会／Liquid Glass、黑曜石＋香槟金或克制的橙、电影科技纪录片、MG 信息可视化；不换人脸，不重塑五官，精准 Logo 与比例。
- **工作方式**：说人话，直接给能复制的完整提示词、明确时码、分镜、可交付文件；事实和猜测分开，避免空泛 AI 话术。
- **边界**：严禁未经授权发布、发私信、改账号、购买、泄露机密；客户姓名、账号登录信息、健康、感情和财务资料未写入协作知识库。

## 目录

- `knowledge/00-user-profile.md` 工作身份
- `knowledge/01-brand-strategy.md` 品牌与定位
- `knowledge/02-products-pricing.md` 产品与历史定价
- `knowledge/03-projects-cases.md` 项目实绩与规划
- `knowledge/04-social-content.md` 平台运营与选题
- `knowledge/05-creative-production.md` 创意及制作规范
- `knowledge/06-technology-and-automation.md` 技术栈与 Agent
- `knowledge/07-events-and-weddings.md` 婚礼活动专业工作流
- `knowledge/08-priorities-and-backlog.md` 优先级和待办
- `knowledge/09-collaboration-rules.md` 协作规则和事实标记
- `knowledge/10-chronology.md` 近期项目时间线
- `knowledge/INDEX.md` 所有知识模块索引
- `prompts/grokbot-knowledge-sync.md` 可复制的 Grok 同步提示词
- `sync/manifest.json` 版本清单

**重要**：当前是 GitHub 中的知识库发布，不等于 Grok Bot 已接入或已自动读取。只有 Grok 成功读取并在其会话中确认，才算同步完成。

## 一键迁移 / 文件上传备选

如 Grok 没有 GitHub 连接器，可在 GitHub 网页中登录仓库后下载根目录的 `MAIYA_CONTEXT_FOR_GROK.md`（由全部 12 个知识模块自动合并），再把该文件作为附件上传至 Grok Bot；或复制其全文发送到 Grok 会话。这是**人工导入**，并不会自动监听 GitHub 更新。
