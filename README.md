<div align="center">
  <img src="assets/glab_logo.png" width="96" alt="G-Lab Logo" />
  <h1>Production AI Agent Starter</h1>
  <p><strong>守住每一层边界，构建真正能上线的 AI Agent 系统</strong></p>
  <p>
    <a href="https://ruzonfang.net">🌐 官方网站（免费试读）</a> ·
    <a href="#-快速运行零-api-key">🚀 快速运行</a> ·
    <a href="#-完整-6-大出版级体系">📚 6 大系列路线图</a> ·
    <a href="#-加入-g-lab-智能体工程实验室">✨ 加入社区</a>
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

## 📚 完整 6 大出版级体系（共 136 讲）

本公开仓库为入门与底层原理精选；完整的 **6 大独立系列精装电子书、1080p 动效精讲视频、企业级混合 RAG、LangGraph 人工审批、MCP 治理及 2 大求职王牌全栈项目** 在 **`G-Lab 智能体工程实验室`** 持续连载交付：

- **Series 00 · 《现代 Python 工程实战》**（24 讲 · 零基础到异步后端）
- **Series 01 · 《生产级 AI Agent 工程实战》**（42 讲旗舰主线 · 双全栈项目 + 20 道高频面试题）
- **Series 02 · 《生产级 AI Agent 设计模式》**（24 讲 · 21 大生产模式 + 10 大反模式红宝书）
- **Series 03 · 《从零手写 Coding Agent 运行时内核》**（16 讲 · 会话树 / Steering 队列 / 自动压缩 / Docker 沙箱）
- **Series 04 · 《企业级 RAG 与防幻觉评测实战》**（18 讲 · PDF 表格 / 混合召回 / 错引拦截 / 黄金集 CI）
- **Series 05 · 《MCP 协议、Skills 与企业工具治理》**（12 讲 · 手写 MCP Server / 渐进披露 / 写操作幂等）

👉 在线免费试读第 1.1 讲完整样章与查看全系列目录：**https://ruzonfang.net**

---

## ✨ 加入 G-Lab 智能体工程实验室

如果这个仓库对你有帮助，欢迎先点右上角 **⭐ Star** 支持一下！
想系统吃透生产级 Agent 开发、获取完整 6 大系列精装电子书、1080p 精讲视频、双企业级王牌项目源码与主笔 **赖客（Like）** 专属答疑，欢迎微信扫码加入知识星球：

<div align="center">
  <img src="assets/xingqiu_qr.png" width="210" alt="G-Lab 智能体工程实验室知识星球" />
  <p><sub>微信扫码加入「G-Lab 智能体工程实验室」· 早鸟阶梯价开放中 · 官方支持 3 天无理由退款</sub></p>
</div>
