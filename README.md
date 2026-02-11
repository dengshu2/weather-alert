
# QWeather Alert (和风天气 API 客户端)

这是一个基于 [和风天气 (QWeather)](https://www.qweather.com/) API V7 的 Python 客户端工具。该项目旨在提供一种简单、模块化的方式来获取天气预报数据，支持 JWT 认证以提高安全性，并集成了本地城市查找功能以减少 API 调用次数。

## ✨ 主要功能

*   **JWT 认证**: 使用和风天气推荐的 EdDSA (Ed25519) 算法生成 JWT Token 进行身份验证，无需在 URL 中暴露 API Key。
*   **本地城市查找**: 内置 `China-City-List-latest.csv` 数据，支持通过城市名称（中文或英文拼音）直接查找 Location ID，避免调用计费的城市搜索 API。
*   **配置管理**: 使用 `.env` 文件管理敏感配置（Project ID, Key ID, Private Key 等），避免硬编码。
*   **命令行接口**: 支持通过命令行参数灵活指定查询城市、预报天数和语言。

## 🚀 快速开始

### 1. 环境准备

本项目使用 [uv](https://github.com/astral-sh/uv) 进行依赖管理，但也支持标准的 `pip`。

**使用 uv (推荐):**
```bash
# 同步依赖
uv sync

# 运行
uv run main.py
```

**使用 pip:**
```bash
# 创建虚拟环境
python3 -m venv .venv
source .venv/bin/activate

# 安装依赖
pip install httpx pyjwt cryptography python-dotenv
```

### 2. 配置 .env

项目根目录下提供了一个 `.env.example` 模板文件。

1.  复制 `.env.example` 为 `.env`:
    ```bash
    cp .env.example .env
    ```
2.  编辑 `.env` 文件，填入你的和风天气控制台信息：
    *   `QWEATHER_KID`: 凭据 ID (Key ID)
    *   `QWEATHER_SUB`: 项目 ID (Subject ID)
    *   `QWEATHER_PRIVATE_KEY_PATH`: 下载的私钥文件绝对路径 (例如 `/path/to/private.key`)
    *   `QWEATHER_LOCATION_ID`: 默认查询的城市 ID (例如 `101010100` 代表北京)

### 3. 使用方法

**默认运行 (使用 .env 配置的城市):**
```bash
python main.py
```

**指定城市查找 (自动搜索本地数据库):**
```bash
# 中文名查找
python main.py --city "广州"

# 英文/拼音查找 (不区分大小写)
python main.py --city "Shanghai"
```

**指定预报天数和语言:**
```bash
# 查看未来 7 天预报 (需订阅相关套餐)，使用英文输出
python main.py --city "Shenzhen" --days "7d" --lang "en"
```

## 📂 项目结构

```text
weather-alert/
├── .env                  # ⚠️ 配置文件 (包含敏感信息，不要提交到 Git)
├── .env.example          # 配置文件模板
├── client.py             # QWeather API 客户端核心逻辑 (JWT 生成, HTTP 请求)
├── config.py             # 配置加载模块
├── data/
│   └── China-City-List-latest.csv  # 本地城市数据 (包含 Location ID)
├── docs/                 # 开发文档 (API 参考等)
├── location_manager.py   # 本地城市查找逻辑
├── main.py               # 程序入口 (命令行参数处理)
└── pyproject.toml        # 项目依赖定义
```

## 📝 开发说明

*   **新增 API**: 编辑 `client.py`，在 `WeatherClient` 类中添加相应的方法（例如获取实时天气 `fetch_weather_now`）。
*   **数据更新**: 定期从和风天气官网下载最新的城市列表 CSV，替换 `data/` 目录下的文件即可。

## ⚠️ 注意事项

*   请务必保管好你的私钥文件 (`.pem` 或 `.key`)，不要将其内容直接复制到代码库中。
*   免费版 API 通常仅支持未来 3 天 (`3d`) 的预报，如需 7 天或 15 天预报请确认你的账号订阅类型。
