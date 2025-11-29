# 乙肝核心抗体（HBcAb）阳性率分析工具

这是一个用于分析不同年龄人群中乙肝核心抗体（HBcAb）阳性率的工具集，包含Python数据分析脚本和Web可视化工具。

## 功能特点

- 📊 **数据分析**: 计算不同年龄组的HBcAb阳性率
- 📈 **数据可视化**: 生成柱状图和折线图展示阳性率趋势
- 🌐 **Web界面**: 提供交互式Web工具，无需编程即可使用
- 📁 **数据导出**: 支持CSV、JSON、Excel格式导出
- 🎲 **示例数据**: 内置示例数据生成功能

## 文件说明

- `hbcab_analysis.py` - Python数据分析脚本
- `hbcab_calculator.html` - Web可视化工具（可直接在浏览器中打开）
- `sample_data.csv` - 示例数据文件
- `requirements.txt` - Python依赖包列表

## 安装和使用

### Python脚本使用

1. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

2. **运行分析脚本**
   ```bash
   python hbcab_analysis.py
   ```

3. **在代码中使用**
   ```python
   from hbcab_analysis import HBcAbAnalyzer
   
   # 创建分析器
   analyzer = HBcAbAnalyzer()
   
   # 方式1: 使用示例数据
   analyzer.generate_sample_data(n=1000)
   
   # 方式2: 从CSV文件加载
   analyzer.load_data_from_csv('sample_data.csv')
   
   # 方式3: 从字典加载
   data = {
       'age': [25, 32, 45, 18, 67],
       'hbcab_positive': [0, 1, 1, 0, 1]
   }
   analyzer.load_data_from_dict(data)
   
   # 计算各年龄组阳性率
   results = analyzer.calculate_prevalence_by_age_group()
   print(results)
   
   # 绘制图表
   analyzer.plot_prevalence(results, save_path='prevalence.png')
   
   # 导出结果
   analyzer.export_results(results, 'results.csv', format='csv')
   ```

### Web工具使用

1. **打开HTML文件**
   - 直接在浏览器中打开 `hbcab_calculator.html`
   - 无需安装任何软件

2. **使用步骤**
   - 选择输入方式（手动输入或示例数据）
   - 输入各年龄组的数据（年龄范围、检测人数、阳性人数）
   - 点击"计算阳性率"按钮
   - 查看统计结果和可视化图表

## 数据格式

### CSV文件格式
CSV文件应包含以下列：
- `age`: 年龄（整数）
- `hbcab_positive`: HBcAb检测结果（0=阴性，1=阳性）

示例：
```csv
age,hbcab_positive
25,0
32,1
45,1
18,0
67,1
```

### 年龄组设置

默认年龄组：
- 0-10岁
- 11-20岁
- 21-30岁
- 31-40岁
- 41-50岁
- 51-60岁
- 61-70岁
- 71岁及以上

可以自定义年龄组：
```python
custom_age_groups = [
    (0, 18),    # 儿童青少年
    (19, 35),   # 青年
    (36, 50),   # 中年
    (51, 65),   # 中老年
    (66, 200)   # 老年
]
results = analyzer.calculate_prevalence_by_age_group(custom_age_groups)
```

## 输出结果

分析结果包含以下信息：
- **年龄组**: 年龄范围
- **检测人数**: 该年龄组的检测总人数
- **阳性人数**: 该年龄组的阳性人数
- **阳性率**: 阳性率百分比（阳性人数/检测人数 × 100%）

## 可视化图表

工具会生成以下图表：
1. **柱状图**: 展示各年龄组的阳性率
2. **折线图**: 展示阳性率随年龄变化的趋势

## 导出格式

支持以下导出格式：
- **CSV**: 逗号分隔值文件
- **JSON**: JSON格式文件
- **Excel**: Excel电子表格文件

## 示例输出

```
各年龄组HBcAb阳性率统计
============================================================
   age_group  min_age  max_age  total  positive  prevalence
      0-10         0       10    250        12        4.80
     11-20        11       20    250        20        8.00
     21-30        21       30    250        30       12.00
     31-40        31       40    250        50       20.00
     41-50        41       50    250        75       30.00
     51-60        51       60    250       100       40.00
     61-70        61       70    250       112       44.80
       71+        71      200    250       125       50.00
```

## 注意事项

1. **数据质量**: 确保输入数据的准确性和完整性
2. **样本量**: 建议每个年龄组至少有30-50个样本，以获得可靠的统计结果
3. **年龄分组**: 根据实际需求调整年龄组划分
4. **隐私保护**: 处理真实数据时注意保护患者隐私

## 技术栈

- **Python**: 数据分析
- **Pandas**: 数据处理
- **NumPy**: 数值计算
- **Matplotlib**: 数据可视化
- **Chart.js**: Web图表库
- **HTML/CSS/JavaScript**: Web界面

## 许可证

本项目仅供学习和研究使用。

## 联系方式

如有问题或建议，请提交Issue或Pull Request。
