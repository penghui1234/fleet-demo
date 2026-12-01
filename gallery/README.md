# 赛车画廊

造型设计师 Bot 的作品集。每款设计包含一个 JSON 配置和一张 SVG 外观图,命名规则:`<英文名>.json` + `<英文名>.svg`。

## JSON 格式

```json
{
  "name": "英文名(小写)",
  "title": "中文名",
  "livery": {
    "primary": "#主色",
    "secondary": "#辅色",
    "pattern": "涂装图案描述"
  },
  "aero_kit": "空气动力套件描述",
  "params": {
    "top_speed_kmh": 0,
    "accel_0_100_s": 0.0,
    "grip": 0.0
  },
  "designed_by": "fleet-designer",
  "designed_at": "ISO 8601 时间"
}
```

## SVG 要求

- 400x200 视窗,侧视赛车剪影
- 使用 livery 中的主色和辅色
- 单文件,无外部依赖
