import streamlit as st
from multiapp import MultiApp
from apps import home, analytics_dashboard # import your app modules here
import theme

app = MultiApp()

# 初始化主题
if 'theme' not in st.session_state:
    theme.set_theme('Light')

# 主题切换器
theme.theme_switcher()

st.markdown("""
# Multi-Page App

This multi-page app is using the [streamlit-multiapps](https://github.com/upraneelnihar/streamlit-multiapps) framework developed by [Praneel Nihar](https://medium.com/@u.praneel.nihar). Also check out his [Medium article](https://medium.com/@u.praneel.nihar/building-multi-page-web-app-using-streamlit-7a40d55fa5b4).

""")

# Add all your application here
app.add_app("Home", home.app)
# app.add_app("Data", data.app)  # 暂时注释，因为scikit-learn与Python 3.13不兼容
# app.add_app("Model", model.app)  # 暂时注释，因为scikit-learn与Python 3.13不兼容
app.add_app("Analytics Dashboard", analytics_dashboard.app)
# The main app
app.run()
