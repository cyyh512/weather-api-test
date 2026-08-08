# weather-api-test

基于 Pytest + Requests 的接口自动化测试项目，用于验证 OpenWeatherMap 天气查询接口的功能正确性。

## 技术栈
- Python 3.14+
- Requests
- Pytest
- Pytest-HTML

## 测试覆盖
- 5个城市：广州、深圳、东莞、佛山、上海
- 校验项：状态码、返回字段完整性、温度合理性

## 快速开始
```bash
pip install -r requirements.txt
pytest bing_search.py --html=report.html --self-contained-html