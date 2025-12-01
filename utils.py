import streamlit as st

def init_theme():
    """初始化主题设置"""
    if 'theme' not in st.session_state:
        st.session_state.theme = 'light'  # 默认主题为浅色

def toggle_theme():
    """切换主题"""
    if st.session_state.theme == 'light':
        st.session_state.theme = 'dark'
    else:
        st.session_state.theme = 'light'

def get_theme_styles():
    """根据当前主题返回样式"""
    if st.session_state.theme == 'dark':
        return {
            'bg_color': '#1E1E1E',
            'text_color': '#FFFFFF',
            'sidebar_bg': '#2D2D30',
            'card_bg': '#2D2D2D',
            'primary_color': '#0078D4',
            'secondary_color': '#50E3C2'
        }
    else:
        return {
            'bg_color': '#FFFFFF',
            'text_color': '#000000',
            'sidebar_bg': '#F0F2F6',
            'card_bg': '#F5F7FA',
            'primary_color': '#0078D4',
            'secondary_color': '#50E3C2'
        }

def apply_theme():
    """应用主题样式"""
    styles = get_theme_styles()
    
    # 注入自定义CSS
    st.markdown(f"""    <style>        body {{            background-color: {styles['bg_color']};            color: {styles['text_color']};        }}        .stApp {{            background-color: {styles['bg_color']};        }}        .stSidebar {{            background-color: {styles['sidebar_bg']};        }}        .stCard {{            background-color: {styles['card_bg']};        }}        .stButton>button {{            background-color: {styles['primary_color']};            color: white;        }}        .stButton>button:hover {{            background-color: {styles['secondary_color']};        }}    </style>    """, unsafe_allow_html=True)
