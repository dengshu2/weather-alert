# 实时天气 API 文档

Source: https://dev.qweather.com/docs/api/weather/weather-now/

## 请求路径

```
/v7/weather/now
```

## 参数

#### 查询参数

- **location (必选)**
  需要查询地区的 LocationID 或以英文逗号分隔的[经度,纬度坐标]（十进制，最多支持小数点后两位）。LocationID 可通过 GeoAPI 获取。
  例如 `location=101010100` 或 `location=116.41,39.92`

- **lang**
  多语言设置。

- **unit**
  数据单位设置，可选值包括 `unit=m`（公制单位，默认）和 `unit=i`（英制单位）。

## 请求示例

```bash
curl -X GET --compressed \
  -H 'Authorization: Bearer your_token' \
  'https://your_api_host/v7/weather/now?location=101010100'
```

## 返回数据

返回数据是 JSON 格式并进行了 Gzip 压缩。

```json
{
  "code": "200",
  "updateTime": "2020-06-30T22:00+08:00",
  "fxLink": "http://hfx.link/2ax1",
  "now": {
    "obsTime": "2020-06-30T21:40+08:00",
    "temp": "24",
    "feelsLike": "26",
    "icon": "101",
    "text": "多云",
    "wind360": "123",
    "windDir": "东南风",
    "windScale": "1",
    "windSpeed": "3",
    "humidity": "72",
    "precip": "0.0",
    "pressure": "1003",
    "vis": "16",
    "cloud": "10",
    "dew": "21"
  },
  "refer": {
    "sources": [
      "QWeather",
      "NMC",
      "ECMWF"
    ],
    "license": [
      "QWeather Developers License"
    ]
  }
}
```

#### 字段说明

- `code`: 状态码
- `updateTime`: 当前 API 的最近更新时间
- `fxLink`: 当前数据的响应式页面
- `now.obsTime`: 数据观测时间
- `now.temp`: 温度，默认单位：摄氏度
- `now.feelsLike`: 体感温度，默认单位：摄氏度
- `now.icon`: 天气状况的图标代码
- `now.text`: 天气状况的文字描述
- `now.wind360`: 风向 360 角度
- `now.windDir`: 风向
- `now.windScale`: 风力等级
- `now.windSpeed`: 风速，公里/小时
- `now.humidity`: 相对湿度，百分比数值
- `now.precip`: 过去 1 小时降水量，默认单位：毫米
- `now.pressure`: 大气压强，默认单位：百帕
- `now.vis`: 能见度，默认单位：公里
- `now.cloud`: 云量，百分比数值。可能为空
- `now.dew`: 露点温度。可能为空
