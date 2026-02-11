# 实时空气质量 API 文档

Source: https://dev.qweather.com/docs/api/air-quality/air-current/

## 请求路径

```
/airquality/v1/current/{latitude}/{longitude}
```

## 参数

#### 路径参数

- **latitude (必选)**: 所需位置的纬度。十进制，最多支持小数点后两位。
- **longitude (必选)**: 所需位置的经度。

#### 查询参数

- **lang**: 多语言设置。

## 请求示例

```bash
curl -X GET --compressed \
  -H 'Authorization: Bearer your_token' \
  'https://your_api_host/airquality/v1/current/39.90/116.40'
```

## 返回数据

```json
{
  "metadata": { ... },
  "indexes": [
    {
      "code": "us-epa",
      "name": "AQI (US)",
      "aqi": 46,
      "category": "Good",
      "primaryPollutant": { "name": "PM 2.5" },
      // ...
    }
  ],
  "pollutants": [
    {
      "code": "pm2p5",
      "name": "PM 2.5",
      "concentration": { "value": 11.0, "unit": "μg/m3" }
    },
    // ...
  ],
  "stations": [ ... ]
}
```

#### 字段说明

- `indexes`: 空气质量指数列表
  - `code`: AQI 种类 (如 us-epa, qaqi)
  - `aqi`: AQI 值
  - `category`: 空气质量类别
  - `primaryPollutant`: 首要污染物
  - `health`: 健康影响及建议
- `pollutants`: 污染物详细数据
  - `code`: 污染物代码 (pm2p5, pm10, no2, so2, o3, co)
  - `concentration.value`: 浓度值
  - `subIndexes`: 分指数
- `stations`: 监测站信息
