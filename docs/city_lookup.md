# 城市搜索 API 文档

Source: https://dev.qweather.com/docs/api/geoapi/city-lookup/

## 请求路径

```
/geo/v2/city/lookup
```

## 参数

#### 查询参数

- **location (必选)**
  需要查询地区的名称，支持文字、以英文逗号分隔的[经度,纬度坐标]（十进制，最多支持小数点后两位）、[LocationID]或[Adcode]（仅限中国城市）。
  例如 `location=北京` 或 `location=116.41,39.92`

  - **模糊搜索**: 当 location 传递的为文字时，支持模糊搜索，即用户可以只输入城市名称一部分进行搜索，最少一个汉字或2个字符。结果将按照相关性和 Rank 值进行排列。
    例如 `location=bei`，将返回与 bei 相关性最强的若干结果，包括黎巴嫩的贝鲁特和中国的北京市。

  - **重名**: 当 location 传递的为文字时，可能会出现重名的城市。例如陕西省西安市、吉林省辽源市下辖的西安区和黑龙江省牡丹江市下辖的西安区。此时会根据 Rank 值排序返回所有结果。

- **adm**
  城市的上级行政区划，可设定只在某个行政区划范围内进行搜索，用于排除重名城市或对结果进行过滤。
  例如 `adm=beijing`
  如请求参数为 `location=chaoyang&adm=beijing` 时，返回的结果只包括北京市的朝阳区，而不包括辽宁省的朝阳市。

- **range**
  搜索范围，可设定只在某个国家或地区范围内进行搜索，国家和地区名称需使用 ISO 3166 所定义的国家代码。如果不设置此参数，搜索范围将在所有城市。
  例如 `range=cn`

- **number**
  返回结果的数量，取值范围 1-20，默认返回 10 个结果。

- **lang**
  多语言设置。

## 请求示例

```bash
curl -X GET --compressed \
  -H 'Authorization: Bearer your_token' \
  'https://your_api_host/geo/v2/city/lookup?location=beij'
```

*请将 `your_token` 替换为你的 JWT 身份认证，将 `your_api_host` 替换为你的 API Host。*

## 返回数据

返回数据是 JSON 格式并进行了 Gzip 压缩。

```json
{
  "code": "200",
  "location": [
    {
      "name": "北京",
      "id": "101010100",
      "lat": "39.90499",
      "lon": "116.40529",
      "adm2": "北京",
      "adm1": "北京市",
      "country": "中国",
      "tz": "Asia/Shanghai",
      "utcOffset": "+08:00",
      "isDst": "0",
      "type": "city",
      "rank": "10",
      "fxLink": "https://www.qweather.com/weather/beijing-101010100.html"
    },
    ...
  ],
  "refer": {
    "sources": [
      "QWeather"
    ],
    "license": [
      "QWeather Developers License"
    ]
  }
}
```

#### 字段说明

- `code`: 状态码
- `location.name`: 地区/城市名称
- `location.id`: 地区/城市 ID
- `location.lat`: 地区/城市纬度
- `location.lon`: 地区/城市经度
- `location.adm2`: 地区/城市的上级行政区划名称
- `location.adm1`: 地区/城市所属一级行政区域
- `location.country`: 地区/城市所属国家名称
- `location.tz`: 地区/城市所在时区
- `location.utcOffset`: 地区/城市目前与 UTC 时间偏移的小时数
- `location.isDst`: 地区/城市是否当前处于夏令时。1 表示当前处于夏令时，0 表示当前不是夏令时。
- `location.type`: 地区/城市的属性
- `location.rank`: 地区评分
- `location.fxLink`: 该地区的天气预报网页链接
- `refer.sources`: 原始数据来源
- `refer.license`: 数据许可或版权声明
