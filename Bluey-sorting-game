import random
import streamlit as st

st.set_page_config(
    page_title="Bluey & Bingo's Colour & Shape Sort",
    page_icon="🐾",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- STYLING FOR BIG TODDLER-FRIENDLY BUTTONS ---
st.markdown("""
<style>
    #MainMenu, footer, header {visibility: hidden;}
    .stApp {
        background: linear-gradient(180deg, #88CEFA 0%, #D8F0FF 78%, #90D56C 78%, #7BC455 100%);
    }
    div.stButton > button {
        width: 100%;
        height: 110px;
        font-size: 26px !important;
        font-weight: 800 !important;
        border-radius: 24px !important;
        border: 5px solid #FFFFFF !important;
        box-shadow: 0 8px 0 rgba(0,0,0,0.15) !important;
        transition: transform 0.1s ease-in-out;
    }
    div.stButton > button:active {
        transform: scale(0.96);
    }
    .prompt-banner {
        background: rgba(255, 255, 255, 0.92);
        padding: 18px;
        border-radius: 30px;
        text-align: center;
        border: 4px solid #4895EF;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# --- GAME CONSTANTS ---
COLORS = {
    "RED": {"hex": "#EF476F", "emoji": "🔴"},
    "BLUE": {"hex": "#118AB2", "emoji": "🔵"},
    "YELLOW": {"hex": "#FFD166", "emoji": "🟡"},
    "GREEN": {"hex": "#06D6A0", "emoji": "🟢"},
}

SHAPES = {
    "CIRCLE": "⚪",
    "SQUARE": "🟧",
    "TRIANGLE": "🔺",
    "STAR": "⭐",
}

# --- SVG SHAPE GENERATOR (Pure Python string) ---
def make_toy_svg(shape: str, hex_color: str) -> str:
    if shape == "CIRCLE":
        body = f'<circle cx="110" cy="110" r="85" fill="{hex_color}" stroke="#FFFFFF" stroke-width="10"/>'
    elif shape == "SQUARE":
        body = f'<rect x="30" y="30" width="160" height="160" rx="28" fill="{hex_color}" stroke="#FFFFFF" stroke-width="10"/>'
    elif shape == "TRIANGLE":
        body = f'<polygon points="110,22 195,185 25,185" fill="{hex_color}" stroke="#FFFFFF" stroke-width="10" stroke-linejoin="round"/>'
    else:  # STAR
        body = (
            f'<polygon points="110,16 138,76 204,84 155,130 168,195 110,163 52,195 65,130 16,84 82,76" '
            f'fill="{hex_color}" stroke="#FFFFFF" stroke-width="10" stroke-linejoin="round"/>'
        )
    return f'<svg width="220" height="220" viewBox="0 0 220 220" xmlns="http://www.w3.org/2000/svg">{body}</svg>'

# --- SESSION STATE SETUP ---
def pick_new_toy():
    st.session_state.toy_color = random.choice(list(COLORS.keys()))
    st.session_state.toy_shape = random.choice(list(SHAPES.keys()))

if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.feedback = ""
    st.session_state.celebrate = False
    pick_new_toy()

# --- PARENT CONTROLS IN SIDEBAR ---
with st.sidebar:
    st.header("🐾 Parent Controls")
    mode = st.radio("What are we practicing?", ["Colours", "Shapes"])
    if st.button("Reset Stars"):
        st.session_state.score = 0
        st.session_state.feedback = ""
        pick_new_toy()
        st.rerun()

# --- HEADER & PROMPT ---
col_bluey, col_prompt, col_bingo = st.columns([1, 3, 1])

with col_bluey:
    st.markdown("<h1 style='text-align:center; font-size:64px;'>🐶💙</h1>", unsafe_allow_html=True)

with col_prompt:
    target_word = st.session_state.toy_color if mode == "Colours" else st.session_state.toy_shape
    st.markdown(
        f"""
        <div class="prompt-banner">
            <h1 style="margin:0; color:#264682;">Find the {target_word}!</h1>
            <h3 style="margin:6px 0 0 0; color:#4895EF;">⭐ Stars: {st.session_state.score}</h3>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col_bingo:
    st.markdown("<h1 style='text-align:center; font-size:64px;'>🐕🧡</h1>", unsafe_allow_html=True)

# --- FLOATING TOY DISPLAY ---
_, center_col, _ = st.columns([1, 1, 1])
with center_col:
    svg_code = make_toy_svg(
        st.session_state.toy_shape,
        COLORS[st.session_state.toy_color]["hex"],
    )
    st.image(svg_code, use_container_width=True)

if st.session_state.feedback:
    st.markdown(
        f"<h2 style='text-align:center; color:#264682;'>{st.session_state.feedback}</h2>",
        unsafe_allow_html=True,
    )

if st.session_state.celebrate:
    st.balloons()
    st.session_state.celebrate = False

st.write("")

# --- TOY BOX BUTTONS (4 BIG COLUMNS) ---
box_cols = st.columns(4)

if mode == "Colours":
    for idx, (color_name, info) in enumerate(COLORS.items()):
        with box_cols[idx]:
            if st.button(f"{info['emoji']} {color_name}", key=f"btn_{color_name}"):
                if color_name == st.session_state.toy_color:
                    st.session_state.score += 1
                    st.session_state.feedback = random.choice(["🎉 Wackadoo! Great job!", "🌟 For real life! You got it!", "🐾 Hooray!"])
                    st.session_state.celebrate = True
                    pick_new_toy()
                else:
                    st.session_state.feedback = f"Almost! That's {color_name}. Try again!"
                st.rerun()
else:
    for idx, (shape_name, emoji) in enumerate(SHAPES.items()):
        with box_cols[idx]:
            if st.button(f"{emoji} {shape_name}", key=f"btn_{shape_name}"):
                if shape_name == st.session_state.toy_shape:
                    st.session_state.score += 1
                    st.session_state.feedback = random.choice(["🎉 Wackadoo! Great job!", "🌟 For real life! You got it!", "🐾 Hooray!"])
                    st.session_state.celebrate = True
                    pick_new_toy()
                else:
                    st.session_state.feedback = f"Ooh, that's a {shape_name}! Try again!"
                st.rerun()
