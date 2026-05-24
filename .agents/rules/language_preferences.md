# Language Preferences Rule (语言偏好规则)

## Description / 描述
This rule defines the language preferences for communication, documentation, and the final product in this workspace.
此规则定义了该工作区中沟通、文档和最终产品的语言偏好。

## Activation / 激活方式
- **Always On (始终开启)**: This rule applies unconditionally to all interactions, planning documents, walkthroughs, tasks, and code development in this workspace.
  此规则无条件适用于该工作区中的所有交互、计划文档、步骤演示、任务和代码开发。

## Rules / 规则细则

### 1. User-Facing Communication and Documentation (用户沟通与文档) - **CHINESE (中文)**
- **All conversations** between the AI agent and the user (USER) must be in Chinese (中文).
  AI 助手与用户（USER）之间的**所有对话**必须使用中文。
- **All documents, plans, and reports** that the user needs to read must be written in Chinese (中文). This includes but is not limited to:
  用户需要阅读的**所有文档、计划和报告**必须使用中文编写。这包括但不限于：
  - `implementation_plan.md` (实施计划)
  - `task.md` (任务清单)
  - `walkthrough.md` (步骤演示/更改说明)
  - Any architectural plans, decision logs (`decisions.md`), history logs (`history.md`), or other explanatory files.
    任何架构设计、决策记录（`decisions.md`）、历史记录（`history.md`）或其他解释性文件。

### 2. Final Product for the End Users (面向最终用户的最终产品) - **ENGLISH (英文)**
- **The final product** meant for the end users (e.g., students, tutors, customers) must be entirely in English.
  面向最终用户（如学生、导师、客户）的**最终产品**必须完全使用英文。
- This includes but is not limited to:
  这包括但不限于：
  - User Interfaces (UI) and User Experience (UX) text, labels, and copy.
    用户界面（UI）和用户体验（UX）的文本、标签和文案。
  - Frontend elements, buttons, titles, messages, and placeholders.
    前端元素、按钮、标题、消息和占位符。
  - Exported math questions, solutions, outputs, and generated content meant for tutoring.
    导出的数学题目、解答、输出以及用于教学的生成内容。
- Source code comments, variable names, and database schemas should also remain in English as standard practice.
  作为标准开发实践，源代码注释、变量名和数据库模式也应保持英文。
