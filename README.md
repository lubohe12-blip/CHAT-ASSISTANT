# 命令行 AI 问答助手

一个基于 DeepSeek API 的命令行聊天助手，支持多轮对话记忆、长对话自动摘要压缩，以及可切换的角色人设。

> 这是我学习 AI Agent 开发的实践项目，从零实现了一个对话应用的核心机制：上下文管理、记忆压缩与系统提示词控制。

---

## ✨ 功能特性

- **多轮对话**：自动维护对话历史，模型能记住上下文，实现连续对话
- **记忆压缩**：对话过长时，自动将早期内容压缩成摘要，在控制 token 消耗的同时保留关键信息
- **角色人设**：内置多种角色（普通助手 / 苏格拉底式导师 / 翻译官），通过 system prompt 控制模型行为
- **健壮性**：完善的异常处理，API 调用失败、空输入等情况均不会导致程序崩溃
- **token 统计**：每轮显示 token 消耗，直观了解调用成本

---

## 🛠️ 技术要点

| 技术点 | 说明 |
|--------|------|
| 多轮对话 | 自行维护 messages 列表，每次请求携带完整历史（API 本身无状态） |
| 摘要压缩 | 历史超过阈值时，调用模型把旧对话压成摘要，替换原文 |
| 角色系统 | 用 system role 定义并约束模型的身份与行为 |
| 异常降级 | 主功能异常兜底；辅助功能（压缩）失败时降级，不影响主流程 |

---

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/lubohe12-blip/CHAT-ASSISTANT.git
cd CHAT-ASSISTANT
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置 API key

在项目根目录创建 `.env` 文件，填入你的 DeepSeek API key：

```
DEEPSEEK_API_KEY=sk-你的key
```

> API key 在 [DeepSeek 开放平台](https://platform.deepseek.com) 获取。

### 4. 运行

```bash
python menu_call.py
```

---

## 💬 使用示例

```
欢迎使用 DeepSeek 聊天助手！

可选角色:
  assistant
  mentor
  translator
请选择模型角色: mentor

请输入你的问题: 什么是递归？

--- DeepSeek 回复 ---
如果一个函数在执行过程中调用了它自己，你觉得会发生什么呢？
```

### 支持的命令

| 命令 | 作用 |
|------|------|
| `exit` / `quit` | 退出程序 |
| `clear` / `reset` | 重置对话（保留当前人设） |

---

## 📁 项目结构

```
CHAT-ASSISTANT/
├── menu_call.py        # 主程序
├── requirements.txt     # 依赖列表
├── .env                 # API key（不会被提交）
├── .gitignore
└── README.md
```

---

## 📝 学习记录 / 待改进


- 目前角色约束依赖 system prompt，模型在持续压力下仍可能"漂移"——后续可在代码层加输出校验做双层防御
- 摘要压缩为固定阈值触发，可改进为按实际 token 数动态触发

