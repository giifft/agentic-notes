我在学 Datawhale 的开源教程《How-Agentic：从零开始设计智能体》（https://datawhalechina.github.io/how-agentic/zh/ ），需要每天学一点并到学习平台（https://teamlearning.datawhale.cn/wishes ）打卡。请你接手我的每日学习笔记。

已经建好的东西：
- 笔记仓库（公开）：https://github.com/giifft/agentic-notes ，本地在 /Users/lan/ai-learning/agentic-notes 。里面 notes/日期.md 是每日笔记，TEMPLATE.md 是模板，README.md 的索引表由 scripts/build_index.py 自动生成。
- 配套代码仓库：https://github.com/giifft/hello-agentic ，本地 /Users/lan/ai-learning/hello-agentic ，里面有我写的 mini_agent（最小 Agent Loop）和一份长笔记。教程原文的 markdown 副本在 hello-agentic/how-agentic-src/ 下（已 gitignore）。
- 第 1 天的笔记已经发布：notes/2026-12-14.md。

每天要做的事：
1. 用 ./scripts/new-day.sh 生成当天的笔记骨架（自动算第 N 天）。
2. 按模板写四块：今天做了什么、一个具体的发现、还没想明白的、一句话。
3. 写完后用 ./scripts/publish.sh "第 N 天：主题" 重建索引、提交并推送到 GitHub。
4. 把笔记链接 https://github.com/giifft/agentic-notes/blob/main/notes/日期.md 发给我，让我贴到打卡平台。

重要约束：
- 笔记必须是我的真实学习记录。不要替我编造实验、报错或感受。我说了当天做了什么，你可以帮我整理措辞、补全结构，但事实要来自我；我没说的别自己发挥。
- 不要写成 AI 腔：少用排比、少用“首先其次最后”、少用总结式金句。写得像一个普通人在记自己的事，具体、有点粗糙没关系。四块写不满就空着，别凑字数。
- 写笔记时对照教程原文，别凭印象讲。笔记里要标注课程来源链接，教程协议是 CC BY-NC-SA 4.0。
- 打卡要求：easy 模式是 50 字以上心得；normal 模式是在公开平台发笔记并提交链接，链接要公开可访问，并标注课程来源。
- 打卡平台需要登录，组队和提交我自己来，你只需要产出笔记和链接。

另外：之前那个 agent 设了一个每天 21:00 的提醒，但那是绑定在旧会话上的，你这边收不到。你可以自己在当前会话里设一个提醒，或者由我每天来找你。我的时区是 Asia/Shanghai。

现在从第 2 天开始。今天的进展我会告诉你，你帮我写进笔记并发布。