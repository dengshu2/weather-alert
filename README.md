# QWeather Alert (和风天气 CLI)

基于 [和风天气 (QWeather)](https://www.qweather.com/) API V7 的轻量级 Python 客户端。支持 JWT 认证、本地城市快速查找、实时天气/空气质量/预报展示。

## ✨ 特性

*   **安全**: 全程使用 JWT 认证 (EdDSA)，无需暴露 API Key。
*   **高效**: 内置城市数据库，无需调用计费搜索 API 即可定位。
*   **全面**: 实时天气 + 空气质量 + 小时预报 + 每日预报 + 生活指数，一键即达。
*   **便捷**: 支持命令行指定城市、语言和天数。

## 🚀 快速上手

**前置**: 需要 Python 3.8+ 及 [uv](https://github.com/astral-sh/uv) (推荐) 或 pip。

### 1. 安装与配置

```bash
# 克隆仓库
git clone https://github.com/your-repo/weather-alert.git
cd weather-alert

# 复制配置模版
cp .env.example .env
```

编辑 `.env` 填入您的和风天气凭据 (`QWEATHER_KID`, `QWEATHER_SUB`, `QWEATHER_PRIVATE_KEY_PATH`)。

### 2. 运行

**使用 uv (推荐):**

```bash
uv sync            # 初始化依赖
uv run main.py     # 默认查询北京
```

**使用 pip:**

```bash
# 创建虚拟环境并安装依赖
python3 -m venv .venv
source .venv/bin/activate
pip install httpx pyjwt cryptography python-dotenv

# 运行
python main.py
```

### 3. 常用命令

```bash
# 查询指定城市 (自动匹配中文或拼音)
uv run main.py --city "广州"
uv run main.py --city "Shanghai"

# 英文输出 + 7天预报
uv run main.py --city "Shenzhen" --days "7d" --lang "en"
```

## 📂 结构简介

*   `client.py`: API 请求与 JWT 核心逻辑
*   `location_manager.py`: 本地城市搜索与数据映射
*   `main.py`: CLI 入口与数据看板展示
*   `data/`: 城市列表 CSV 数据库

## ⚠️ 注意

*   **私钥文件**: 请妥善保管您的 `.key` 私钥文件，**切勿上传至代码库**。
*   **API 限制**: 免费版 API 仅支持 3 天 (`3d`) 预报；部分空气质量监测站可能数据缺省。
