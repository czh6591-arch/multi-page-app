import streamlit as st

# 定义主题颜色
THEMES = {
    'Light': {
        'primaryColor': '#0066cc',
        'backgroundColor': '#ffffff',
        'secondaryBackgroundColor': '#f0f2f6',
        'textColor': '#000000',
        'font': 'sans serif'
    },
    'Dark': {
        'primaryColor': '#0066cc',
        'backgroundColor': '#1e1e1e',
        'secondaryBackgroundColor': '#2e2e2e',
        'textColor': '#ffffff',
        'font': 'sans serif'
    }
}

def set_theme(theme_name):
    """设置主题"""
    theme = THEMES.get(theme_name, THEMES['Light'])
    for key, value in theme.items():
        st.markdown(
            f"""<style>
            :root {{
                --primary-color: {value};
            }}
            </style>""",
            unsafe_allow_html=True
        )
    # 保存主题到session_state
    st.session_state.theme = theme_name

def get_theme():
    """获取当前主题"""
    return st.session_state.get('theme', 'Light')

def theme_switcher():
    """主题切换器组件"""
    current_theme = get_theme()
    new_theme = st.sidebar.selectbox(
        'Theme',
        ['Light', 'Dark'],
        index=0 if current_theme == 'Light' else 1
    )
    if new_theme != current_theme:
        set_theme(new_theme)
        # 强制刷新页面以应用新主题
        st.rerun()
