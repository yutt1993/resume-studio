---
name: resume-studio
description: 用 HTML 源文件 + 本地 Chrome 渲染，帮用户或他人制作/修改精美简历 PDF。当用户需要：(1) 从头做一份新简历；(2) 根据 JD 修改旧简历（帮自己或帮别人）；(3) 把现有 .html 简历导出为 PDF。风格上追求"UI 设计级"的排版质感——清晰层级、克制配色、稳定栅格，而非花哨装饰。
---

# 简历工作室（Resume Studio）

用可编辑的 HTML 编写简历源文件，再经本机 Chrome + Playwright 渲染为打印友好的 PDF。
默认采用带 UI 设计语言的「ui-modern」模板；另附 沉稳双栏 / 清新蓝灰 / 极简纯白 三套备选。

## 资源位置
- 模板：`templates/`（`ui-modern.html` 为旗舰默认；其余三套可按岗位气质选用）
- 渲染：`scripts/render_pdf.py` —— `python3 scripts/render_pdf.py --in X.html --out X.pdf --paper A4`
- 依赖：本机 `playwright`(python) + `/Applications/Google Chrome.app`（已具备）
- 中文离线兜底：`Noto Sans SC` 在线优先，`STHeiti` 系统兜底，不会缺字。

## 风格规范（UI 设计语言）
简历要"好看、有设计感"，但必须是打印友好、HR 可读的。遵循：
- **设计令牌（Design Tokens）**：颜色/间距/字号全部用 CSS 变量集中管理，改色一键生效。
  - 主色深藏蓝 `#1f3a5f`、强调色暖琥珀 `#cf8a3c`（克制，仅用于关键点）、次要灰 `#6b7787`、分隔线 `#e7ecf2`。
- **8px 间距栅格**：所有 padding/margin 取 4/8/12/16/24/32，节奏统一。
- **字号阶梯**：姓名 27 / 区块 14 / 条目 13 / 正文 12 / 次要 11，靠"字重+层级"而非"放大喊话"建立秩序。
- **信息架构**：左栏=身份与元信息（联系/优势/技能/学历），右栏=叙事主体（定位/对照/经历）。一眼可读。
- **克制装饰**：用细发丝线、左侧强调线、kicker 小标题、pill 标签建立层次；**禁止阴影/渐变/动效/hover**（打印失真且显廉价）。
- **对齐与留白**：严格左对齐，区块间用统一间距呼吸；一页为佳（最多两页）。

> 反 AI slop 原则：避免默认圆角卡片堆砌、避免无意义渐变、避免"科技感"滥用。
> 设计感来自层级、节奏与配色纪律，而不是装饰数量。

## 内容规范
- 必含姓名与联系方式；亮点前置，确保 HR 第一眼看到。
- 经历用 **STAR** 原则，强调行动与数字结果。
- 4–6 个模块；按相关性/含金量/时效性决定详略。
- **绝不造假**：学历、在职时间、业绩数字必须真实（如博士未毕业须如实标注）。

## 工作流 A：创建新简历
1. 询问心仪模板（出示 `templates/` 预览图供选），默认 `ui-modern`。
2. 交互式收集经历与信息（勿一轮压问）。
3. 编写 `<姓名>.html`，套用模板的令牌与栅格。
4. 渲染并校验页数：`python3 scripts/render_pdf.py --in <姓名>.html --out <姓名>.pdf`
5. 拆图/截图自检排版，再交付。

## 工作流 B：修改旧简历（含帮他人）
1. 收旧简历（PDF/HTML/DOCX）+ 目标 JD。
2. 读旧简历：PDF 先按页拆图再逐页理解；HTML 直接读源。要点记笔记，**勿把抽取内容直接当制品交付**。
3. 对照 JD 起草 `<姓名>.changes.md`：关键词、必要项、侧重点、需删/弱内容。缺信息再问。
4. 选模板/样式策略（可编辑 HTML 就地改；仅有 PDF/DOCX 则选模板重写）。
5. 编写 `<姓名>.html` → 渲染 → 校对交付（同 A4/5）。

## 工作流 C：仅编译
已有 `.html` 时直接：`python3 scripts/render_pdf.py --in <path> --out <name>.pdf --paper A4`

## 预览自检
- 页数：`python3 -c "from PyPDF2 import PdfReader;print(len(PdfReader('x.pdf').pages))"`
- 可视：用 Chrome 对 HTML 截图（full_page）检查视觉，再导出 PDF。
