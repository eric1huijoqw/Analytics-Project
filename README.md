# 保险数据分析项目 (Insurance Analytics Project)

## 📊 项目概述
这是一个综合的保险数据分析项目，旨在通过数据科学方法深入分析保险行业的关键指标、特征和趋势。

## 🎯 主要研究方向

### 1. **数字分析 (Numerical Analysis)**
- 保费分析与预测
- 索赔率统计
- 理赔周期分析
- 客户生命周期价值 (CLV)
- 风险评分模型

### 2. **特征工程 (Feature Engineering)**
- 客户特征分析
- 保单特征提取
- 理赔特征建模
- 风险特征识别
- 文本特征处理

### 3. **数据建模**
- 回归分析 (预测保费、理赔额)
- 分类模型 (风险等级分类)
- 聚类分析 (客户分群)
- 时间序列分析 (趋势预测)

## 📁 项目结构

```
Analytics-Project/
├── data/
│   ├── raw/              # 原始数据
│   ├── processed/        # 处理后的数据
│   └── features/         # 特征工程输出
├── notebooks/
│   ├── 01_eda.ipynb      # 探索性数据分析
│   ├── 02_preprocessing.ipynb
│   ├── 03_feature_engineering.ipynb
│   ├── 04_modeling.ipynb
│   └── 05_analysis.ipynb
├── src/
│   ├── data_loader.py    # 数据加载
│   ├── preprocessing.py  # 数据预处理
│   ├── features.py       # 特征工程
│   ├── models.py         # 模型定义
│   └── utils.py          # 工具函数
├── results/
│   ├── models/           # 训练的模型
│   ├── figures/          # 可视化图表
│   └── reports/          # 分析报告
├── requirements.txt      # 项目依赖
├── config.yaml          # 配置文件
└── README.md            # 项目文档
```

## 🔧 技术栈

- **Python 3.8+**
- **数据处理**: pandas, numpy
- **数据可视化**: matplotlib, seaborn, plotly
- **机器学习**: scikit-learn, xgboost
- **统计分析**: scipy, statsmodels
- **深度学习**: tensorflow/pytorch (可选)

## 📈 分析维度

| 维度 | 关键指标 | 方法 |
|------|---------|------|
| **保费分析** | 平均保费、保费增长率、保费分布 | 描述统计、可视化 |
| **风险评估** | 索赔率、赔付率、风险等级 | 分类模型、风险评分 |
| **客户分析** | 客户获取成本、留存率、CLV | 聚类、RFM分析 |
| **趋势预测** | 未来保费、索赔量预测 | 时间序列、回归 |
| **特征关联** | 特征与理赔的关系 | 相关性分析、SHAP |

## 🚀 快速开始

### 1. 环境设置
```bash
pip install -r requirements.txt
```

### 2. 数据准备
将原始保险数据放入 `data/raw/` 目录

### 3. 运行分析
```bash
python src/preprocessing.py
jupyter notebook notebooks/01_eda.ipynb
```

## 📝 分析流程

1. **数据探索** → 了解数据分布和特征
2. **数据清洗** → 处理缺失值、异常值
3. **特征工程** → 创建新特征，提高模型性能
4. **数据建模** → 构建预测和分类模型
5. **结果可视化** → 生成图表和报告

## 📊 预期输出

- 详细的EDA报告
- 特征重要性排名
- 预测模型和精度评估
- 可视化仪表板
- 业务洞察报告

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License

---

**最后更新**: 2026-08-20
