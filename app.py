import streamlit as st
import streamlit.components.v1 as components
import os

# 1. Force the layout to utilize 100% of the screen width
st.set_page_config(
    page_title="Shreem Analytics | AI Market Intelligence Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Inject CSS helper adjustments to strip Streamlit's default padding blocks
st.markdown("""
    <style>
        /* Eliminate top whitespace gaps on the dashboard canvas */
        .block-container { padding-top: 0rem; padding-bottom: 0rem; padding-left: 0rem; padding-right: 0rem; }
        iframe { display: block; }
    </style>
""", unsafe_allow_html=True)

# 3. Path pointer to where your main standalone file is kept
# Make sure your 'shreem-ai-intelligence-report.html' is in the exact same folder!
html_filename = "shreem-ai-intelligence-report.html"

if os.path.exists(html_filename):
    with open(html_filename, "r", encoding="utf-8") as f:
        html_content = f.read()
    
    # 4. Stream onto the viewport. 
    # Height set to 3200px to display tables and lists without inner scrollbar loops
    components.html(html_content, height=3200, scrolling=True)
else:
    st.error(f"❌ Initialization Error: Could not locate '{html_filename}' in the active root path.")
    st.info("💡 Solution: Please ensure your HTML code file is saved inside the same folder directory alongside this 'app1.py' script.")