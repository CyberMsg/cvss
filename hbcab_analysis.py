#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乙肝核心抗体（HBcAb）阳性率分析工具
分析不同年龄人群中HBcAb阳性率
"""

import pandas as pd
import numpy as np
import json
from typing import Dict, List, Tuple
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
matplotlib.rcParams['axes.unicode_minus'] = False


class HBcAbAnalyzer:
    """HBcAb阳性率分析器"""
    
    def __init__(self, data: pd.DataFrame = None):
        """
        初始化分析器
        
        Args:
            data: 包含年龄和HBcAb检测结果的DataFrame
                  需要包含 'age' 和 'hbcab_positive' 列
        """
        self.data = data
        
    def load_data_from_dict(self, data_dict: Dict):
        """
        从字典加载数据
        
        Args:
            data_dict: 格式为 {'age': [...], 'hbcab_positive': [...]}
        """
        self.data = pd.DataFrame(data_dict)
        
    def load_data_from_csv(self, filepath: str):
        """从CSV文件加载数据"""
        self.data = pd.read_csv(filepath)
        
    def calculate_prevalence_by_age_group(
        self, 
        age_groups: List[Tuple[int, int]] = None
    ) -> pd.DataFrame:
        """
        计算不同年龄组的阳性率
        
        Args:
            age_groups: 年龄组列表，格式为 [(min, max), ...]
                       如果为None，使用默认年龄组
        
        Returns:
            包含年龄组、检测人数、阳性人数、阳性率的DataFrame
        """
        if self.data is None:
            raise ValueError("数据未加载，请先加载数据")
            
        if age_groups is None:
            # 默认年龄组：0-10, 11-20, 21-30, 31-40, 41-50, 51-60, 61-70, 71+
            age_groups = [
                (0, 10), (11, 20), (21, 30), (31, 40), 
                (41, 50), (51, 60), (61, 70), (71, 200)
            ]
        
        results = []
        
        for min_age, max_age in age_groups:
            # 筛选年龄组
            age_mask = (self.data['age'] >= min_age) & (self.data['age'] <= max_age)
            age_data = self.data[age_mask]
            
            if len(age_data) == 0:
                continue
                
            # 计算统计量
            total = len(age_data)
            positive = age_data['hbcab_positive'].sum()
            prevalence = (positive / total * 100) if total > 0 else 0
            
            results.append({
                'age_group': f'{min_age}-{max_age if max_age < 200 else "+"}',
                'min_age': min_age,
                'max_age': max_age,
                'total': total,
                'positive': positive,
                'prevalence': round(prevalence, 2)
            })
        
        return pd.DataFrame(results)
    
    def generate_sample_data(self, n: int = 1000) -> pd.DataFrame:
        """
        生成示例数据
        
        Args:
            n: 样本数量
        
        Returns:
            生成的DataFrame
        """
        np.random.seed(42)
        
        # 生成年龄分布（模拟真实人群）
        ages = np.random.choice(
            range(0, 100),
            size=n,
            p=[0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08] + [0.02] * 90
        )
        
        # 生成阳性率（年龄越大，阳性率越高，模拟HBV感染历史）
        # 使用逻辑函数模拟年龄相关的阳性率
        age_factor = ages / 100
        positive_prob = 0.1 + 0.4 * (1 / (1 + np.exp(-5 * (age_factor - 0.5))))
        positive_prob = np.clip(positive_prob, 0.05, 0.6)
        
        # 生成阳性结果
        hbcab_positive = np.random.binomial(1, positive_prob, size=n)
        
        self.data = pd.DataFrame({
            'age': ages,
            'hbcab_positive': hbcab_positive
        })
        
        return self.data
    
    def plot_prevalence(self, results_df: pd.DataFrame = None, 
                       save_path: str = None):
        """
        绘制阳性率图表
        
        Args:
            results_df: 结果DataFrame，如果为None则自动计算
            save_path: 保存路径，如果为None则显示图表
        """
        if results_df is None:
            results_df = self.calculate_prevalence_by_age_group()
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # 柱状图
        bars = ax1.bar(results_df['age_group'], results_df['prevalence'], 
                      color='steelblue', alpha=0.7)
        ax1.set_xlabel('年龄组', fontsize=12)
        ax1.set_ylabel('阳性率 (%)', fontsize=12)
        ax1.set_title('不同年龄组HBcAb阳性率', fontsize=14, fontweight='bold')
        ax1.grid(axis='y', alpha=0.3)
        ax1.set_ylim(0, max(results_df['prevalence']) * 1.2)
        
        # 添加数值标签
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}%',
                    ha='center', va='bottom', fontsize=10)
        
        # 折线图
        ax2.plot(results_df['age_group'], results_df['prevalence'], 
                marker='o', linewidth=2, markersize=8, color='coral')
        ax2.fill_between(results_df['age_group'], results_df['prevalence'], 
                        alpha=0.3, color='coral')
        ax2.set_xlabel('年龄组', fontsize=12)
        ax2.set_ylabel('阳性率 (%)', fontsize=12)
        ax2.set_title('不同年龄组HBcAb阳性率趋势', fontsize=14, fontweight='bold')
        ax2.grid(alpha=0.3)
        ax2.set_ylim(0, max(results_df['prevalence']) * 1.2)
        
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"图表已保存至: {save_path}")
        else:
            plt.show()
    
    def export_results(self, results_df: pd.DataFrame, 
                      filepath: str, format: str = 'csv'):
        """
        导出结果
        
        Args:
            results_df: 结果DataFrame
            filepath: 保存路径
            format: 格式 ('csv', 'json', 'excel')
        """
        if format == 'csv':
            results_df.to_csv(filepath, index=False, encoding='utf-8-sig')
        elif format == 'json':
            results_df.to_json(filepath, orient='records', force_ascii=False, indent=2)
        elif format == 'excel':
            results_df.to_excel(filepath, index=False)
        else:
            raise ValueError(f"不支持的格式: {format}")
        
        print(f"结果已导出至: {filepath}")


def main():
    """主函数 - 示例用法"""
    print("=" * 60)
    print("乙肝核心抗体（HBcAb）阳性率分析工具")
    print("=" * 60)
    
    # 创建分析器
    analyzer = HBcAbAnalyzer()
    
    # 生成示例数据
    print("\n正在生成示例数据...")
    sample_data = analyzer.generate_sample_data(n=2000)
    print(f"生成了 {len(sample_data)} 条记录")
    print(f"总体阳性率: {sample_data['hbcab_positive'].mean() * 100:.2f}%")
    
    # 计算各年龄组阳性率
    print("\n正在计算各年龄组阳性率...")
    results = analyzer.calculate_prevalence_by_age_group()
    
    # 显示结果
    print("\n" + "=" * 60)
    print("各年龄组HBcAb阳性率统计")
    print("=" * 60)
    print(results.to_string(index=False))
    
    # 绘制图表
    print("\n正在生成可视化图表...")
    analyzer.plot_prevalence(results, save_path='hbcab_prevalence.png')
    
    # 导出结果
    analyzer.export_results(results, 'hbcab_results.csv', format='csv')
    analyzer.export_results(results, 'hbcab_results.json', format='json')
    
    print("\n分析完成！")


if __name__ == '__main__':
    main()
