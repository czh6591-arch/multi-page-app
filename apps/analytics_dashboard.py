import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime, timedelta
from utils import init_theme, apply_theme, toggle_theme

def generate_sample_data(start_date, end_date, selected_metrics):
    """生成示例数据"""
    # 生成日期范围
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # 生成数据
    data = []
    for date in dates:
        row = {'date': date}
        for metric in selected_metrics:
            # 生成带有趋势和噪声的随机数据
            trend = (date - start_date).days / len(dates)
            noise = np.random.normal(0, 10)
            if metric == 'Sales':
                row[metric] = int(1000 + trend * 500 + noise)
            elif metric == 'Revenue':
                row[metric] = int(5000 + trend * 2000 + noise)
            elif metric == 'Customers':
                row[metric] = int(500 + trend * 200 + noise)
            elif metric == 'Conversion Rate':
                row[metric] = round(3 + trend * 2 + noise / 100, 2)
        data.append(row)
    
    return pd.DataFrame(data)

def app():
    # 初始化和应用主题
    init_theme()
    apply_theme()
    
    st.title('Analytics Dashboard')
    
    # 主题切换按钮
    st.sidebar.button('Toggle Theme', on_click=toggle_theme)
    
    # 左侧 sidebar 控件
    st.sidebar.header('Filters')
    
    # 日期选择器
    start_date = st.sidebar.date_input('Start Date', datetime.now() - timedelta(days=30))
    end_date = st.sidebar.date_input('End Date', datetime.now())
    
    # 多选框（选指标）
    metrics = ['Sales', 'Revenue', 'Customers', 'Conversion Rate']
    selected_metrics = st.sidebar.multiselect('Select Metrics', metrics, default=['Sales', 'Revenue'])
    
    # 滑块（选范围）
    data_range = st.sidebar.slider('Data Range', 0, 100, (0, 100))
    
    # 将 datetime.date 转换为 pandas.Timestamp
    start_date = pd.Timestamp(start_date)
    end_date = pd.Timestamp(end_date)
    
    # 生成示例数据
    df = generate_sample_data(start_date, end_date, selected_metrics)
    
    # 应用数据范围过滤器
    if not df.empty:
        min_value = df[selected_metrics].min().min()
        max_value = df[selected_metrics].max().max()
        range_min = min_value + (max_value - min_value) * data_range[0] / 100
        range_max = min_value + (max_value - min_value) * data_range[1] / 100
        
        # 过滤数据
        mask = pd.Series([False] * len(df))
        for metric in selected_metrics:
            mask |= (df[metric] >= range_min) & (df[metric] <= range_max)
        df_filtered = df[mask]
    else:
        df_filtered = df
    
    # 主页面内容
    if not df_filtered.empty:
        # 折线图
        st.header('Trend Analysis')
        fig_line = px.line(df_filtered, x='date', y=selected_metrics, 
                            title='Metrics Trend Over Time')
        st.plotly_chart(fig_line)
        
        # 柱状图
        st.header('Daily Summary')
        fig_bar = px.bar(df_filtered, x='date', y=selected_metrics, 
                          title='Daily Metrics Summary')
        st.plotly_chart(fig_bar)
        
        # 可排序表格
        st.header('Detailed Data')
        st.dataframe(df_filtered, use_container_width=True)
    else:
        st.write('No data available for the selected filters.')
