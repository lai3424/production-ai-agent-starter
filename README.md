<div align="center">
  <img src="assets/glab_logo.png" width="96" alt="G-Lab Logo" />
  <h1>Production AI Agent Starter</h1>
  <p><strong>守住每一层边界，构建真正能上线的 AI Agent 系统</strong></p>
  <p>
    <a href="https://ruzonfang.net">官方网站</a> ·
    <a href="https://ruzonfang.net/courses">全部课程</a> ·
    <a href="https://ruzonfang.net/learn">试看 0.1 / 1.1 视频</a> ·
    <a href="https://ruzonfang.net/roadmap">成长路线图</a>
  </p>
</div>

---

> **出品**：`G-Lab 智能体工程实验室`（主笔：**赖客 / Like**）
> **官网与在线试读**：https://ruzonfang.net

本仓库是 **《G-Lab · 生产级 AI Agent 工程实战》** 的官方公开开源起步仓，收录了从现代 Python 工程骨架、6 层方案选型对比到 **100 行纯 Python 零框架 ReAct Agent** 的核心可运行代码。**所有实验均支持零 API Key 本地秒级跑通 `pytest`（Mock 模式），同时支持无缝切换 DeepSeek / 通义千问 / Gemini / OpenAI 真实大模型。**

---

## 📦 公开开源实验目录

| 目录 | 对应内容 | 你将直接带走什么 |
| :--- | :--- | :--- |
| `00_python_foundations/` | 现代 Python 工程速通（6 套） | `uv` 标准 `src/` 骨架、安全 JSON 拆包、迷你 `@agent_tool` 装饰器、Pydantic v2 退款契约、`asyncio` 限流超时调度器、正则脱敏日志器 |
| `01_selection_demo/` | 架构第一课：什么时候不该用 Agent？ | 差旅审批「硬上 Agent 翻车版」vs「确定性路由 + 模型超时降级修复版」完整对比与 10 条 `pytest` 用例 |
| `02_zero_framework_react/` | 100 行纯 Python 零框架手写 Agent | 不依赖任何重型框架，手写带步数预算护栏与工具异常隔离的 ReAct 主循环 |

---

## 🚀 快速运行（零 API Key）

推荐使用 `uv`（或任意 Python 3.11+ 环境）：

- 📥 **一键直接下载打包好的代码包（不熟悉 Git 的新手推荐）**：[点击下载 G-Lab_Starter_Labs_v1.zip](https://github.com/lai3424/production-ai-agent-starter/raw/main/downloads/G-Lab_Starter_Labs_v1.zip)

```bash
# 1. 克隆仓库
git clone https://github.com/lai3424/production-ai-agent-starter.git
cd production-ai-agent-starter

# 2. 运行 1.1 差旅审批翻车与修复对比演示
cd 01_selection_demo
python demo.py
pytest -v test_router.py

# 3. 运行 100 行纯 Python 零框架 ReAct Agent 测试
cd ../02_zero_framework_react
pytest -v test_react_agent.py
```

---

## 📚 完整学习中心与课程体系

本公开仓库为开源起步精选；完整的 **1080p 原画精讲视频、完整精排电子书、全套 42 讲工业级源码与持续扩充的 AI 工程系列** 均已在 G-Lab 官方学习中心上线：

- 🌐 **官方网站**：https://ruzonfang.net
- 🎬 **免费试看 0.1 / 1.1 高清视频**：https://ruzonfang.net/learn
- 📚 **全部课程广场**：https://ruzonfang.net/courses
- 🧭 **AI 工程成长路线图（6 大阶段 · 36 项能力）**：https://ruzonfang.net/roadmap
- 📝 **G-Lab 专栏与 AI 热点**：https://ruzonfang.net/articles

如果这个仓库对你有帮助，欢迎点右上角 **⭐ Star** 支持！有任何课程咨询，可直接访问 https://ruzonfang.net 点击右下角在线客服。
