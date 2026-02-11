# 逐小时天气预报 API 文档

Source: https://dev.qweather.com/docs/api/weather/weather-hourly-forecast/

## 请求路径

```
/v7/weather/{hours}
```

## 参数

#### 路径参数

- **hours (必选)**
  预报小时数，支持最多 168 小时预报，可选值：
  - `24h`: 24 小时预报
  - `72h`: 72 小时预报
  - `168h`: 168 小时预报

#### 查询参数

- **location (必选)**
  需要查询地区的 LocationID 或经纬度坐标。
  例如 `location=101010100`

- **lang**
  多语言设置。

- **unit**
  单位设置。

## 请求示例

```bash
curl -X GET --compressed \
  -H 'Authorization: Bearer your_token' \
  'https://your_api_host/v7/weather/24h?location=101010100'
```

## 返回数据

```json
{
  "code": "200",
  "updateTime": "2021-02-16T13:35+08:00",
  "fxLink": "http://hfx.link/2ax1",
  "hourly": [
    {
      "fxTime": "2021-02-16T15:00+08:00",
      "temp": "2",
      "icon": "100",
      "text": "晴",
      "wind360": "335",
      "windDir": "西北风",
      "windScale": "3-4",
      "windSpeed": "20",
      "humidity": "11",
      "pop": "0",
      "precip": "0.0",
      "pressure": "1025",
      "cloud": "0",
      "dew": "-25"
    }
    // ...
  ]
}
```

#### 字段说明

- `hourly.fxTime`: 预报时间
- `hourly.temp`: 温度
- `hourly.icon`: 天气图标代码
- `hourly.text`: 天气状况文字描述
- `hourly.wind360`: 风向 360 角度
- `hourly.windDir`: 风向
- `hourly.windScale`: 风力等级
- `hourly.windSpeed`: 风速
- `hourly.humidity`: 相对湿度
- `hourly.pop`: 逐小时降水概率（百分比），可能为空
- `hourly.precip`: 当前小时累计降水量
- `hourly.pressure`: 大气压强
- `hourly.cloud`: 云量
- `hourly.dew`: 露点温度
