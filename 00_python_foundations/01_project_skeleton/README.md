# 第 0.1 讲配套实验：现代 Python 生产级工程骨架

> 主笔：赖客（Like） · `G-Lab Press`

## 快速运行（零密钥）

```bash
uv sync
uv run pytest -v
```

*(注：如需切换真实大模型，请复制 `.env.example` 为 `.env` 并填写 `LLM_API_KEY`；`.env` 已被 `.gitignore` 屏蔽，绝不会被提交至 Git。)*
