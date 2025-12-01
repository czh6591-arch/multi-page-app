import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime, timedelta

# 生成示例数据
def generate_sample_data():
    dates = pd.date_range(start=datetime.now() - timedelta(days=365), end=datetime.now(), freq='D')
    data = {
        'Date': dates,
        'Sales': np.random.randint(1000, 5000, size=len(dates)),
        'Profit': np.random.randint(100, 1000, size=len(dates)),
        'Customers': np.random.randint(50, 200, size=len(dates)),
        'Products': np.random.randint(20, 100, size=len(dates))
    }
    return pd.DataFrame(data)

def app():
    st.title('Analytics Dashboard')
    st.write('This is the `Analytics Dashboard` page of the multi-page app.')
    
    # 生成示例数据
    df = generate_sample_data()
    
    # 侧边栏控件
    st.sidebar.header('Filters')
    
    # 日期选择器
    start_date = st.sidebar.date_input('Start Date', df['Date'].min())
    end_date = st.sidebar.date_input('End Date', df['Date'].max())
    
    # 多选框（选指标）
    metrics = st.sidebar.multiselect(
        'Select Metrics',
        ['Sales', 'Profit', 'Customers', 'Products'],
        default=['Sales', 'Profit']
    )
    
    # 滑块（选范围）
    # 使用session_state保存滑块的当前值
    if 'sales_range' not in st.session_state:
        st.session_state.sales_range = (int(df['Sales'].min()), int(df['Sales'].max()))
    
    sales_range = st.sidebar.slider(
        'Sales Range',
        min_value=int(df['Sales'].min()),
        max_value=int(df['Sales'].max()),
        value=st.session_state.sales_range
    )
    
    # 更新session_state中的滑块值
    st.session_state.sales_range = sales_range
    
    # 过滤数据
    filtered_df = df[(df['Date'] >= pd.to_datetime(start_date)) & (df['Date'] <= pd.to_datetime(end_date))]
    filtered_df = filtered_df[(filtered_df['Sales'] >= sales_range[0]) & (filtered_df['Sales'] <= sales_range[1])]
    
    # 主页面内容
    st.header('Data Visualization')
    
    # 折线图
    if metrics:
        st.subheader('Line Chart')
        line_fig = px.line(filtered_df, x='Date', y=metrics, title='Metrics Over Time')
        st.plotly_chart(line_fig)
    
    # 柱状图
    st.subheader('Bar Chart')
    # 按月份汇总数据
    monthly_df = filtered_df.resample('M', on='Date').sum().reset_index()
    monthly_df['Month'] = monthly_df['Date'].dt.strftime('%Y-%m')
    bar_fig = px.bar(monthly_df, x='Month', y='Sales', title='Monthly Sales')
    st.plotly_chart(bar_fig)
    
    # 可排序表格
    st.subheader('Data Table')
    st.dataframe(filtered_df, use_container_width=True)
