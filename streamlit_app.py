"""
Streamlit Web Interface for Edge Retail Bot
Fixed with auto-clear input box
"""

import streamlit as st
import sys
from pathlib import Path

# Add project directory to path
sys.path.append(str(Path(__file__).parent.absolute()))

from edge_retail_bot import EdgeRetailBot

# Page config - MUST be first command
st.set_page_config(
    page_title="Retail Assistant",
    page_icon="🛍️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Simple CSS for clean UI
st.markdown("""
<style>
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Main container - everything inside this box */
    .main-box {
        max-width: 650px;
        margin: 20px auto;
        background: white;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        overflow: hidden;
        border: 1px solid #e0e0e0;
    }

    /* Header - Dark background for visibility */
    .header-box {
        background: #2c3e50;
        padding: 20px;
        text-align: center;
        color: white;
        border-bottom: 3px solid #3498db;
    }

    .header-box h1 {
        margin: 0;
        font-size: 28px;
        font-weight: 600;
        color: white;
    }

    .header-box p {
        margin: 8px 0 0 0;
        font-size: 14px;
        color: #ecf0f1;
        opacity: 1;
    }

    /* Quick questions section - at TOP */
    .quick-box {
        padding: 15px 20px;
        background: #f8f9fa;
        border-bottom: 2px solid #e9ecef;
    }

    .quick-title {
        color: #495057;
        font-size: 14px;
        font-weight: 600;
        margin-bottom: 12px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    /* Streamlit button override */
    .stButton button {
        background: white;
        border: 1px solid #dee2e6;
        border-radius: 25px;
        padding: 8px 5px;
        font-size: 13px;
        font-weight: 500;
        color: #2c3e50;
        width: 100%;
        transition: all 0.2s;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }

    .stButton button:hover {
        background: #3498db;
        color: white;
        border-color: #3498db;
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(52,152,219,0.3);
    }

    /* Clear button */
    .clear-btn {
        margin-top: 10px;
    }

    .clear-btn button {
        background: #fff5f5 !important;
        border-color: #feb2b2 !important;
        color: #c53030 !important;
        font-weight: 600 !important;
    }

    .clear-btn button:hover {
        background: #c53030 !important;
        color: white !important;
        border-color: #c53030 !important;
    }

    /* Chat area */
    .chat-box {
        background: #f5f7fa;
        padding: 20px;
        height: 350px;
        overflow-y: auto;
        border-bottom: 1px solid #e9ecef;
    }

    /* Message bubbles */
    .user-message {
        text-align: right;
        margin-bottom: 15px;
    }

    .user-bubble {
        background: #3498db;
        color: white;
        padding: 10px 15px;
        border-radius: 18px 18px 5px 18px;
        display: inline-block;
        max-width: 70%;
        font-size: 14px;
        text-align: left;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    }

    .bot-message {
        text-align: left;
        margin-bottom: 15px;
    }

    .bot-bubble {
        background: white;
        color: #2d3748;
        padding: 10px 15px;
        border-radius: 18px 18px 18px 5px;
        display: inline-block;
        max-width: 70%;
        font-size: 14px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    }

    /* Badge */
    .badge {
        font-size: 11px;
        padding: 3px 10px;
        border-radius: 15px;
        margin-top: 6px;
        display: inline-block;
        font-weight: 500;
    }

    .faq-badge {
        background: #fff3cd;
        color: #856404;
        border: 1px solid #ffeeba;
    }

    .ai-badge {
        background: #d4edda;
        color: #155724;
        border: 1px solid #c3e6cb;
    }

    /* Input area */
    .input-box {
        padding: 15px 20px;
        background: white;
        display: flex;
        gap: 10px;
        border-top: 1px solid #e9ecef;
    }

    /* Text input */
    .stTextInput {
        flex: 1;
    }

    .stTextInput input {
        border: 2px solid #e9ecef;
        border-radius: 25px;
        padding: 10px 18px;
        font-size: 14px;
        width: 100%;
        transition: all 0.2s;
    }

    .stTextInput input:focus {
        border-color: #3498db;
        box-shadow: 0 0 0 3px rgba(52,152,219,0.1);
        outline: none;
    }

    /* Send button */
    .send-btn button {
        background: #3498db !important;
        color: white !important;
        border: none !important;
        padding: 10px 25px !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        border-radius: 25px !important;
        white-space: nowrap;
        box-shadow: 0 2px 5px rgba(52,152,219,0.3) !important;
    }

    .send-btn button:hover {
        background: #2980b9 !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 10px rgba(52,152,219,0.4) !important;
    }

    /* Footer */
    .footer-box {
        background: #f8f9fa;
        padding: 12px;
        text-align: center;
        border-top: 1px solid #e9ecef;
        font-size: 12px;
        color: #6c757d;
    }
</style>
""", unsafe_allow_html=True)


# Initialize bot
@st.cache_resource
def init_bot():
    return EdgeRetailBot(model_name="llama3.2:3b")


# Load bot
try:
    bot = init_bot()
    bot_loaded = True
except Exception as e:
    bot_loaded = False

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I'm your retail assistant. How can I help you today?"}
    ]

# Initialize input key counter for forcing refresh
if "input_key" not in st.session_state:
    st.session_state.input_key = 0

# MAIN CONTAINER - Everything inside this box
st.markdown('<div class="main-box">', unsafe_allow_html=True)

# HEADER - Dark background for visibility
st.markdown("""
<div class="header-box">
    <h1>🛍️ Retail Assistant</h1>
    <p>Ask me about returns, hours, exchanges, and more!</p>
</div>
""", unsafe_allow_html=True)

# QUICK QUESTIONS - at TOP
st.markdown('<div class="quick-box">', unsafe_allow_html=True)
st.markdown('<div class="quick-title">📋 QUICK QUESTIONS</div>', unsafe_allow_html=True)

# First row - 3 buttons
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("📦 Return Policy", key="q1", use_container_width=True):
        st.session_state.prompt = "What is your return policy?"
with col2:
    if st.button("🕒 Store Hours", key="q2", use_container_width=True):
        st.session_state.prompt = "What are your store hours?"
with col3:
    if st.button("🔄 Exchange", key="q3", use_container_width=True):
        st.session_state.prompt = "How do exchanges work?"

# Second row - 3 buttons
col4, col5, col6 = st.columns(3)
with col4:
    if st.button("💰 Price Match", key="q4", use_container_width=True):
        st.session_state.prompt = "Do you offer price matching?"
with col5:
    if st.button("🎁 Gift Cards", key="q5", use_container_width=True):
        st.session_state.prompt = "Do you sell gift cards?"
with col6:
    if st.button("📋 Products", key="q6", use_container_width=True):
        st.session_state.prompt = "What products do you sell?"

# Clear button
st.markdown('<div class="clear-btn">', unsafe_allow_html=True)
if st.button("🗑️ Clear Conversation", key="clear", use_container_width=True):
    st.session_state.messages = [
        {"role": "assistant", "content": "Chat cleared! How can I help you?"}
    ]
    st.rerun()
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)  # Close quick-box

# CHAT AREA
chat_html = '<div class="chat-box">'

for msg in st.session_state.messages:
    if msg["role"] == "user":
        chat_html += f'<div class="user-message"><div class="user-bubble">{msg["content"]}</div></div>'
    else:
        badge = ""
        if "method" in msg:
            if msg["method"] == "FAQ Match" and "confidence" in msg:
                badge = f'<div><span class="badge faq-badge">📚 FAQ • {msg["confidence"] * 100:.0f}%</span></div>'
            elif "AI Generated" in msg["method"]:
                badge = '<div><span class="badge ai-badge">🤖 AI</span></div>'

        chat_html += f'<div class="bot-message"><div class="bot-bubble">{msg["content"]}{badge}</div></div>'

chat_html += '</div>'
st.markdown(chat_html, unsafe_allow_html=True)

# INPUT AREA - Fixed with form and unique key
st.markdown('<div class="input-box">', unsafe_allow_html=True)

# Use a form to handle submission and auto-clear
with st.form(key=f"chat_form_{st.session_state.input_key}", clear_on_submit=True):
    cols = st.columns([4, 1])
    with cols[0]:
        user_input = st.text_input(
            "Message",
            placeholder="Type your question here...",
            label_visibility="collapsed",
            key=f"user_input_{st.session_state.input_key}"
        )
    with cols[1]:
        st.markdown('<div class="send-btn">', unsafe_allow_html=True)
        submitted = st.form_submit_button("Send", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    if submitted and user_input:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": user_input})

        # Get bot response
        if bot_loaded:
            response = bot.process_query(user_input)
            st.session_state.messages.append({
                "role": "assistant",
                "content": response['answer'],
                "method": response['method'],
                "confidence": response.get('confidence', 0)
            })
        else:
            st.session_state.messages.append({
                "role": "assistant",
                "content": "⚠️ Bot not available.",
                "method": "Error"
            })

        # Increment key to force input clear
        st.session_state.input_key += 1
        st.rerun()

st.markdown('</div>', unsafe_allow_html=True)  # Close input-box

# FOOTER
st.markdown("""
<div class="footer-box">
    ⚡ 100% Local | Zero Cloud Costs | Edge AI
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)  # Close main-box

# Handle quick questions
if "prompt" in st.session_state:
    prompt = st.session_state.pop("prompt")
    st.session_state.messages.append({"role": "user", "content": prompt})

    if bot_loaded:
        response = bot.process_query(prompt)
        st.session_state.messages.append({
            "role": "assistant",
            "content": response['answer'],
            "method": response['method'],
            "confidence": response.get('confidence', 0)
        })

    # Increment key to clear input
    st.session_state.input_key += 1
    st.rerun()