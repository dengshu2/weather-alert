# 每日天气预报 API 文档

Source: https://dev.qweather.com/docs/api/weather/weather-daily-forecast/

## 请求路径

```
/v7/weather/{days}
```

## 参数

#### 路径参数

- **days (必选)**
  预报天数，支持最多 30 天预报，可选值：
  - `3d`: 3 天预报
  - `7d`: 7 天预报
  - `10d`: 10 天预报
  - `15d`: 15 天预报
  - `30d`: 30 天预报

#### 查询参数

- **location (必选)**
  需要查询地区的 LocationID 或以英文逗号分隔的[经度,纬度坐标]。
  例如 `location=101010100` 或 `location=116.41,39.92`

- **lang**
  多语言设置。

- **unit**
  数据单位设置 (m/i)。

## 请求示例

```bash
curl -X GET --compressed \
  -H 'Authorization: Bearer your_token' \
  'https://your_api_host/v7/weather/3d?location=101010100'
```

## 返回数据

```json
{
  "code": "200",
  "updateTime": "2021-11-15T16:35+08:00",
  "fxLink": "http://hfx.link/2ax1",
  "daily": [
    {
      "fxDate": "2021-11-15",
      "sunrise": "06:58",
      "sunset": "16:59",
      "moonrise": "15:16",
      "moonset": "03:40",
      "moonPhase": "盈凸月",
      "moonPhaseIcon": "803",
      "tempMax": "12",
      "tempMin": "-1",
      "iconDay": "101",
      "textDay": "多云",
      "iconNight": "150",
      "textNight": "晴",
      // ... (其他风力、湿度等字段)
    }
    // ...
  ]
}
```

#### 字段说明

- `daily.fxDate`: 预报日期
- `daily.sunrise`: 日出时间
- `daily.sunset`: 日落时间
- `daily.moonrise`: 月升时间
- `daily.moonset`: 月落时间
- `daily.moonPhase`: 月相名称
- `daily.moonPhaseIcon`: 月相图标代码
- `daily.tempMax`: 预报当天最高温度
- `daily.tempMin`: 预报当天最低温度
- `daily.iconDay`: 预报白天天气状况的图标代码
- `daily.textDay`: 预报白天天气状况文字描述
- `daily.iconNight`: 预报夜间天气状况的图标代码
- `daily.textNight`: 预报晚间天气状况文字描述
- `daily.wind360Day`: 预报白天风向 360 角度
- `daily.windDirDay`: 预报白天风向
- `daily.windScaleDay`: 预报白天风力等级
- `daily.windSpeedDay`: 预报白天风速
- `daily.wind360Night`: 预报夜间风向 360 角度
- `daily.windDirNight`: 预报夜间当天风向
- `daily.windScaleNight`: 预报夜间风力等级
- `daily.windSpeedNight`: 预报夜间风速
- `daily.precip`: 预报当天总降水量
- `daily.uvIndex`: 紫外线强度指数
- `daily.humidity`: 相对湿度
- `daily.pressure`: 大气压强
- `daily.vis`: 能见度
- `daily.cloud`: 云量
