# Fleet Demo — 车队经理演示仓库

Kiro Crew「车队经理」客户演示用仓库:一个小型赛车车库配置项目,纯 Python 标准库实现,零第三方依赖。

## 目录结构

- `cars/cars.json` — 车型配置(极速、百公里加速、抓地力)
- `cars/fleet.py` — 车库数据加载与统计
- `tests/` — 单元测试(标准库 unittest)

## 运行测试

```powershell
python -m unittest tests.test_fleet -v
```

## 车型数据规范

- `top_speed_kmh`:官方标称极速,单位 km/h
- `accel_0_100_s`:百公里加速时间,单位秒
- `grip`:抓地力系数,取值 0-1

## 调校说明(草稿)

- 抓地力每提高 0.01,弯道极限速度约提升 0.5%
- rookie 级车型不建议改装极速套件
