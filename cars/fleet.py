"""车库数据加载与统计。"""
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("cars.json")


def load_fleet():
    """加载全部车型配置。"""
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)["cars"]


def get_car(name):
    """按名称查询车型,未找到时抛出 KeyError。"""
    for car in load_fleet():
        if car["name"] == name:
            return car
    raise KeyError(f"未找到车型: {name}")


def fleet_stats():
    """返回车库概览:车型数、最速车型、平均极速。"""
    cars = load_fleet()
    return {
        "count": len(cars),
        "fastest": max(cars, key=lambda c: c["top_speed_kmh"])["name"],
        "avg_top_speed": round(sum(c["top_speed_kmh"] for c in cars) / len(cars), 1),
    }
