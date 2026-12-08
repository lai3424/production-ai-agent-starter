# Lab 1.1：什么时候不用 Agent（审批路由翻车 vs 修复演示）

本实验配套 **《生产级 AI Agent 工程实战》第 1.1 讲**，通过一个真实的“出差审批路由”案例，直观对比两种架构选择：

- `bad_agent_router.py`：**翻车示范**——把确定性审批规则交给 LLM 自由决策，复现不可复现、提示注入绕过权限、延迟费用放大和单点崩溃四大事故。
- `good_workflow_router.py`：**生产级修复**——用确定性代码锁死路由与审计规则，模型只负责生成人类可读摘要，并在模型失败时自动退回固定模板。

## 快速运行（零密钥，无需 API Key）

```bash
cd labs/01_selection_demo
python demo.py
```

## 运行单元测试

```bash
pytest -v test_router.py
```

## 进阶：接入真实大模型体验

如果你想把 `good_workflow_router.py` 里的摘要器换成真实模型（兼容 DeepSeek / 通义千问 / Gemini / OpenAI），设置环境变量后调用 `OpenAICompatibleSummarizer` 即可：

```bash
export LLM_API_KEY="your-api-key"
export LLM_BASE_URL="https://api.deepseek.com/v1"
export LLM_MODEL="deepseek-chat"
```
