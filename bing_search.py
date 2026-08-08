import pytest
import requests

# 测试数据：城市列表（可直接增删改）
cities = ["Guangzhou", "Shenzhen", "Dongguan", "Foshan", "Shanghai"]
appid = "bd5e378503939ddaee76f12ad7a97608"
units = "metric"


# pytest 框架会自动识别以 test_ 开头的函数
@pytest.mark.parametrize("city", cities)  # 参数化装饰器，自动循环每个城市
def test_weather(city):
    """测试单个城市的天气接口"""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={appid}&units={units}"
    
    # 发送请求
    response = requests.get(url, timeout=5)
    data = response.json()
    
    # === 断言区（核心验证） ===
    # 1. 状态码必须为200
    assert response.status_code == 200, f"状态码异常: {response.status_code}"
    # 2. 返回数据必须包含 'main' 字段
    assert "main" in data, f"返回数据缺少 main 字段: {data}"
    # 3. 温度必须为合理数值（大于 -50°C）
    temp = data['main']['temp']
    assert temp > -50, f"温度异常: {temp}°C"
    # ========================
    
    # （可选）打印结果到控制台
    description = data['weather'][0]['description']
    print(f"✅ {city}: {temp}°C, {description}")
    print(f"{city}返回数据:{data}")