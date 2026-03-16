import streamlit as st
from gemini_service import generate_response
from memory_manager import ChatMemory
from prompt_manager import build_prompt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Career Advisor",
    page_icon="🚀",
    layout="wide"
)

# ---------------- CREDENTIALS ----------------
# Registered users stored in session (resets on server restart).
# For persistence, replace with a database or file-based store.
if "registered_users" not in st.session_state:
    st.session_state.registered_users = {
        "admin@career.com": "admin123",
        "user@career.com":  "user123",
    }

# ---------------- AUTH STATE ----------------
if "logged_in"   not in st.session_state: st.session_state.logged_in   = False
if "user_email"  not in st.session_state: st.session_state.user_email  = ""
if "auth_page"   not in st.session_state: st.session_state.auth_page   = "login"   # "login" | "signup"
if "auth_msg"    not in st.session_state: st.session_state.auth_msg    = ("", "")  # (text, type)

# ---------------- CSS ----------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;500;600&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background: #0f0f0f;
    color: white;
    font-family: 'Sora', sans-serif;
}

#MainMenu, footer, header { visibility: hidden; }

/* ── HIDE deploy toolbar / top-right buttons ── */
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
.stDeployButton,
#stDecoration { display: none !important; }

/* ── PASSWORD EYE BUTTON — fit size ── */
[data-testid="stTextInput"] div[data-testid="InputInstructions"] {
    display: none !important;
}

[data-testid="stTextInput"] button {
    width: 28px !important;
    height: 28px !important;
    min-width: 28px !important;
    max-width: 28px !important;
    padding: 4px !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    border-radius: 50% !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    position: absolute !important;
    right: 8px !important;
    top: 50% !important;
    transform: translateY(-50%) !important;
}

[data-testid="stTextInput"] button svg {
    width: 15px !important;
    height: 15px !important;
    flex-shrink: 0 !important;
}

/* make input wrapper relative for absolute eye positioning */
[data-testid="stTextInput"] > div {
    position: relative !important;
}

.block-container {
    max-width: 100% !important;
    padding: 0 40px !important;
}

/* ── AUTH CARD ── */
.auth-wrap {
    max-width: 380px;
    margin: clamp(40px, 8vh, 100px) auto 0;
    background: #171717;
    border: 1px solid #2a2a2a;
    border-radius: 16px;
    padding: 30px 26px 26px;
}

/* ── AUTH INPUTS — medium size ── */
.auth-col [data-testid="stTextInput"] input,
[data-testid="stTextInput"] input {
    font-size: 13px !important;
    padding: 7px 11px !important;
    height: 36px !important;
    border-radius: 8px !important;
}

.auth-col [data-testid="stTextInput"] label,
[data-testid="stTextInput"] label {
    font-size: 12px !important;
    color: #aaa !important;
    margin-bottom: 2px !important;
}

/* ── AUTH BUTTONS — medium size ── */
.auth-col button,
.auth-col [data-testid="baseButton-secondary"] {
    font-size: 13px !important;
    padding: 7px 14px !important;
    height: 36px !important;
    border-radius: 8px !important;
}

.auth-brand {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    margin-bottom: 18px;
}
.auth-brand-icon { font-size: 20px; }
.auth-brand-name {
    font-size: 17px;
    font-weight: 600;
    color: white;
    letter-spacing: 0.2px;
}
.auth-title { font-size: 20px; font-weight: 600; text-align: center; color: white; margin-bottom: 4px; }
.auth-sub   { font-size: 13px; color: #666; text-align: center; margin-bottom: 22px; }

.auth-msg-error {
    background: #2a1515; border: 1px solid #5a2020;
    border-radius: 8px; color: #ff6b6b;
    font-size: 13px; padding: 10px 14px; margin-bottom: 16px; text-align: center;
}
.auth-msg-success {
    background: #0f2a1e; border: 1px solid #1a6640;
    border-radius: 8px; color: #19c37d;
    font-size: 13px; padding: 10px 14px; margin-bottom: 16px; text-align: center;
}

.auth-divider {
    display: flex; align-items: center; gap: 10px;
    margin: 18px 0; color: #444; font-size: 12px;
}
.auth-divider::before,
.auth-divider::after {
    content: ''; flex: 1; height: 1px; background: #2a2a2a;
}

.auth-switch {
    text-align: center; font-size: 13px; color: #666; margin-top: 6px;
}

/* ── TOP-RIGHT LOGOUT ── */
.topbar {
    position: fixed;
    top: 0;
    right: 0;
    z-index: 9999;
    padding: 10px 20px;
    display: flex;
    align-items: center;
    gap: 10px;
}

.topbar-email {
    font-size: 12px;
    color: #666;
    font-family: 'Sora', sans-serif;
}

.logout-btn {
    background: #1e1e1e;
    border: 1px solid #333;
    border-radius: 8px;
    color: #ccc;
    font-size: 12px;
    font-family: 'Sora', sans-serif;
    padding: 6px 14px;
    cursor: pointer;
    transition: border-color 0.2s, color 0.2s;
    text-decoration: none;
}

.logout-btn:hover {
    border-color: #ff6b6b;
    color: #ff6b6b;
}

/* style the topbar logout st.button */
div[data-testid="stHorizontalBlock"]:has(div[data-testid="stVerticalBlock"] button[key="topbar_logout"]) {
    position: fixed;
    top: 8px;
    right: 16px;
    z-index: 9999;
    width: auto !important;
}

/* target the logout button specifically */
button[data-testid="baseButton-secondary"]:has(+ *),
div[data-testid="stVerticalBlock"]:last-child button {
    background: #1e1e1e !important;
    border: 1px solid #333 !important;
    border-radius: 8px !important;
    color: #ccc !important;
    font-size: 12px !important;
    padding: 5px 12px !important;
    height: auto !important;
    min-height: unset !important;
    width: auto !important;
}

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {
    background: #171717;
    border-right: 1px solid #2a2a2a;
}
.sidebar-title { font-size: 20px; font-weight: 600; padding: 20px; color: white; }
.sidebar-stat  { font-size: 13px; color: #888; padding: 0 20px 12px; }
.sidebar-email { font-size: 12px; color: #19c37d; padding: 0 20px 16px; word-break: break-all; }

/* ── CHAT AREA ── */
.chat-container {
    max-width: 860px; margin: auto;
    padding-top: 40px; padding-bottom: 140px;
}

.user-msg { display: flex; justify-content: flex-end; margin-bottom: 18px; }
.user-bubble {
    background: #2f2f2f; padding: 13px 18px;
    border-radius: 18px 18px 4px 18px; max-width: 72%;
    font-size: 15px; line-height: 1.65; color: #f0f0f0;
    white-space: pre-wrap; word-break: break-word;
}

.ai-msg { display: flex; gap: 12px; margin-bottom: 26px; align-items: flex-start; }
.ai-avatar {
    width: 30px; height: 30px; min-width: 30px; border-radius: 50%;
    background: #19c37d; display: flex; align-items: center; justify-content: center;
    font-size: 11px; font-weight: 700; color: black; margin-top: 2px;
}
.ai-bubble { max-width: 78%; font-size: 15px; line-height: 1.75; color: #e0e0e0; word-break: break-word; }
.ai-bubble p  { margin: 0 0 8px 0; }
.ai-bubble ul, .ai-bubble ol { margin: 4px 0 8px 0; padding-left: 20px; }
.ai-bubble li { margin: 0; padding: 1px 0; line-height: 1.65; }

/* ── WELCOME ── */
.welcome { text-align: center; margin-top: clamp(60px, 12vh, 160px); margin-bottom: 36px; }
.welcome h1 { font-size: clamp(24px, 3vw, 38px); font-weight: 600; color: white; margin-bottom: 8px; }
.welcome p  { font-size: 15px; color: #888; }

/* ── STARTER BUTTONS ── */
div[data-testid="stHorizontalBlock"] { gap: 6px !important; }
div[data-testid="stHorizontalBlock"] > div { padding: 0 3px !important; }
div[data-testid="stHorizontalBlock"] button {
    background: #1c1c1c !important; border: 1px solid #333 !important;
    border-radius: 10px !important; color: #ccc !important; font-size: 13px !important;
    padding: 10px !important; width: 100% !important; white-space: normal !important;
    line-height: 1.4 !important; transition: border-color 0.2s, color 0.2s !important;
}
div[data-testid="stHorizontalBlock"] button:hover {
    border-color: #19c37d !important; color: #19c37d !important;
}

/* ── CHAT INPUT ── */
[data-testid="stChatInput"] { max-width: 860px !important; margin: 0 auto !important; }
[data-testid="stChatInput"] > div {
    background: #1e1e1e !important; border: 1px solid #333 !important; border-radius: 14px !important;
}
[data-testid="stChatInputTextArea"] {
    color: white !important; font-size: 15px !important; font-family: 'Sora', sans-serif !important;
}

</style>
""", unsafe_allow_html=True)


# ================================================================
# AUTH PAGES
# ================================================================
if not st.session_state.logged_in:

    USERS = st.session_state.registered_users
    page  = st.session_state.auth_page
    msg_text, msg_type = st.session_state.auth_msg

    # Use columns to constrain widget width to ~380px in the center
    _, col, _ = st.columns([1.5, 1, 1.5])

    with col:
        st.markdown("<div class='auth-col'>", unsafe_allow_html=True)
        st.markdown("<div class='auth-wrap'>", unsafe_allow_html=True)
        if page == "login":
            st.markdown("""
                <div class='auth-brand'>
                    <span class='auth-brand-icon'>🚀</span>
                    <span class='auth-brand-name'>Career Advisor</span>
                </div>
                <div class='auth-title'>Welcome back</div>
                <div class='auth-sub'>Sign in to your account</div>
            """, unsafe_allow_html=True)

            if msg_text:
                css_cls = "auth-msg-success" if msg_type == "success" else "auth-msg-error"
                st.markdown(f"<div class='{css_cls}'>{msg_text}</div>", unsafe_allow_html=True)

            email    = st.text_input("Email", placeholder="you@example.com", key="li_email")
            password = st.text_input("Password", type="password", placeholder="••••••••", key="li_pass")

            if st.button("Sign In", use_container_width=True, key="btn_signin"):
                if email in USERS and USERS[email] == password:
                    st.session_state.logged_in  = True
                    st.session_state.user_email = email
                    st.session_state.auth_msg   = ("", "")
                    st.rerun()
                else:
                    st.session_state.auth_msg = ("Invalid email or password.", "error")
                    st.rerun()

            st.markdown("<div class='auth-divider'>or</div>", unsafe_allow_html=True)

            if st.button("Create an account", use_container_width=True, key="btn_go_signup"):
                st.session_state.auth_page = "signup"
                st.session_state.auth_msg  = ("", "")
                st.rerun()

        else:  # signup page
            st.markdown("""
                <div class='auth-brand'>
                    <span class='auth-brand-icon'>🚀</span>
                    <span class='auth-brand-name'>Career Advisor</span>
                </div>
                <div class='auth-title'>Create account</div>
                <div class='auth-sub'>Join Career Advisor for free</div>
            """, unsafe_allow_html=True)

            if msg_text:
                css_cls = "auth-msg-success" if msg_type == "success" else "auth-msg-error"
                st.markdown(f"<div class='{css_cls}'>{msg_text}</div>", unsafe_allow_html=True)

            new_email  = st.text_input("Email", placeholder="you@example.com", key="su_email")
            new_pass   = st.text_input("Password", type="password", placeholder="Min. 6 characters", key="su_pass")
            new_pass2  = st.text_input("Confirm password", type="password", placeholder="Repeat password", key="su_pass2")

            if st.button("Sign Up", use_container_width=True, key="btn_signup"):
                if not new_email or not new_pass:
                    st.session_state.auth_msg = ("Please fill in all fields.", "error")
                    st.rerun()
                elif "@" not in new_email or "." not in new_email:
                    st.session_state.auth_msg = ("Please enter a valid email address.", "error")
                    st.rerun()
                elif len(new_pass) < 6:
                    st.session_state.auth_msg = ("Password must be at least 6 characters.", "error")
                    st.rerun()
                elif new_pass != new_pass2:
                    st.session_state.auth_msg = ("Passwords do not match.", "error")
                    st.rerun()
                elif new_email in USERS:
                    st.session_state.auth_msg = ("An account with this email already exists.", "error")
                    st.rerun()
                else:
                    st.session_state.registered_users[new_email] = new_pass
                    st.session_state.auth_page = "login"
                    st.session_state.auth_msg  = ("Account created! You can now sign in.", "success")
                    st.rerun()

            st.markdown("<div class='auth-divider'>or</div>", unsafe_allow_html=True)

            if st.button("Back to Sign In", use_container_width=True, key="btn_go_login"):
                st.session_state.auth_page = "login"
                st.session_state.auth_msg  = ("", "")
                st.rerun()

        st.markdown("</div></div>", unsafe_allow_html=True)

    st.stop()


# ================================================================
# MAIN APP
# ================================================================

if "memory" not in st.session_state:
    st.session_state.memory = ChatMemory()
if "conversation_count" not in st.session_state:
    st.session_state.conversation_count = 0
if "pending_input" not in st.session_state:
    st.session_state.pending_input = None

memory: ChatMemory = st.session_state.memory

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("<div class='sidebar-title'>🚀 Career Advisor</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='sidebar-email'>👤 {st.session_state.user_email}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='sidebar-stat'>Conversations: {st.session_state.conversation_count}</div>", unsafe_allow_html=True)

    if st.button("🗑 Clear chat", use_container_width=True):
        st.session_state.memory = ChatMemory()
        st.session_state.conversation_count = 0
        st.session_state.pending_input = None
        st.rerun()

    st.markdown("<hr style='border-color:#2a2a2a;margin:16px 0'>", unsafe_allow_html=True)

    if st.button("🚪 Sign out", use_container_width=True):
        for key in ["logged_in", "user_email", "memory", "conversation_count", "pending_input", "auth_msg"]:
            st.session_state.pop(key, None)
        st.session_state.auth_page = "login"
        st.rerun()


# ---------------- TOP-RIGHT LOGOUT BAR ----------------
st.markdown(
    f"""
    <div class='topbar'>
        <span class='topbar-email'>{st.session_state.user_email}</span>
    </div>
    """,
    unsafe_allow_html=True
)

col_spacer, col_logout = st.columns([9, 1])
with col_logout:
    if st.button("🚪 Log out", key="topbar_logout"):
        for key in ["logged_in", "user_email", "memory", "conversation_count", "pending_input", "auth_msg"]:
            st.session_state.pop(key, None)
        st.session_state.auth_page = "login"
        st.rerun()

# ---------------- STARTER PROMPTS ----------------
STARTERS = [
    "How do I switch careers?",
    "How to prepare for interviews?",
    "Best skills for 2025 jobs?",
    "How to negotiate salary?",
    "Improve LinkedIn profile",
]

if not memory.chat_history:
    st.markdown("""
        <div class="welcome">
            <h1>What do you want to improve today?</h1>
            <p>Ask anything about your career, or pick a suggestion below.</p>
        </div>
    """, unsafe_allow_html=True)

    cols = st.columns(len(STARTERS))
    for i, prompt in enumerate(STARTERS):
        with cols[i]:
            if st.button(prompt, key=f"starter_{i}"):
                st.session_state.pending_input = prompt
                st.rerun()


# ---------------- CHAT DISPLAY ----------------
def md_to_html(text: str) -> str:
    import re
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    lines = text.split("\n")
    result, in_ul, in_ol = [], False, False

    for line in lines:
        ul_match = re.match(r"^[\-\*]\s+(.+)", line)
        ol_match = re.match(r"^\d+\.\s+(.+)", line)
        if ul_match:
            if not in_ul:
                if in_ol: result.append("</ol>"); in_ol = False
                result.append("<ul>"); in_ul = True
            result.append(f"<li>{ul_match.group(1)}</li>")
        elif ol_match:
            if not in_ol:
                if in_ul: result.append("</ul>"); in_ul = False
                result.append("<ol>"); in_ol = True
            result.append(f"<li>{ol_match.group(1)}</li>")
        else:
            if in_ul: result.append("</ul>"); in_ul = False
            if in_ol: result.append("</ol>"); in_ol = False
            stripped = line.strip()
            if stripped:
                stripped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", stripped)
                result.append(f"<p>{stripped}</p>")

    if in_ul: result.append("</ul>")
    if in_ol: result.append("</ol>")
    return "".join(result)


html_parts = ['<div class="chat-container">']
for msg in memory.chat_history:
    if msg["role"] == "user":
        safe = msg["content"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        html_parts.append(f'<div class="user-msg"><div class="user-bubble">{safe}</div></div>')
    else:
        rendered = md_to_html(msg["content"])
        html_parts.append(f'<div class="ai-msg"><div class="ai-avatar">AI</div><div class="ai-bubble">{rendered}</div></div>')
html_parts.append("</div>")
st.markdown("".join(html_parts), unsafe_allow_html=True)


# ---------------- CHAT INPUT ----------------
user_input = st.chat_input("Ask anything about your career…")
if st.session_state.pending_input and not user_input:
    user_input = st.session_state.pending_input
    st.session_state.pending_input = None

if user_input:
    memory.add_user_message(user_input)
    prompt = build_prompt(user_input, memory.get_history())
    with st.spinner("Thinking…"):
        response = generate_response(prompt)
    memory.add_bot_message(response)
    st.session_state.conversation_count += 1
    st.rerun()