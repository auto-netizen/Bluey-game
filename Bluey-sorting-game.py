import io
import random
import streamlit as st
from PIL import Image
from google import genai
from google.genai import types

st.set_page_config(
    page_title="Bluey's Supermarket Game",
    page_icon="🛒",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        #MainMenu, footer, header {visibility: hidden;}
        .block-container { padding: 0.5rem 0.75rem 1.5rem 0.75rem !important; max-width: 500px !important; }
        div.stButton > button {
            width: 100%;
            height: 72px;
            font-size: 22px !important;
            font-weight: 900 !important;
            border-radius: 20px !important;
            border: 4px solid #FFFFFF !important;
            box-shadow: 0 5px 0 rgba(0,0,0,0.14) !important;
        }
        .card {
            background: #FFFFFF;
            border-radius: 22px;
            padding: 10px 14px;
            border: 4px solid #38BDF8;
            box-shadow: 0 4px 0 rgba(0,0,0,0.06);
            text-align: center;
            margin-bottom: 10px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

GROCERY_POOL = [
    {"word": "CARROTS", "symbol": "🥕"},
    {"word": "APPLES", "symbol": "🍎"},
    {"word": "BANANAS", "symbol": "🍌"},
    {"word": "MILK", "symbol": "🥛"},
    {"word": "BREAD", "symbol": "🍞"},
    {"word": "CHEESE", "symbol": "🧀"},
    {"word": "EGGS", "symbol": "🥚"},
    {"word": "COOKIES", "symbol": "🍪"},
    {"word": "STRAWBERRIES", "symbol": "🍓"},
    {"word": "CORN", "symbol": "🌽"},
    {"word": "WATERMELON", "symbol": "🍉"},
    {"word": "ICE CREAM", "symbol": "🍦"},
    {"word": "GRAPES", "symbol": "🍇"},
    {"word": "ORANGES", "symbol": "🍊"},
    {"word": "BROCCOLI", "symbol": "🥦"},
]


def get_api_key() -> str | None:
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return None


@st.cache_data(show_spinner=False)
def generate_supermarket_scene(api_key: str, seed: int, included_words: tuple[str, ...]) -> Image.Image | None:
    client = genai.Client(api_key=api_key)
    items_text = ", ".join(included_words)

    prompt = (
        f"Seed {seed}: Bright, cheerful children's storybook cartoon illustration of Bluey, Bingo, "
        f"Bandit, and Chilli (four blue and orange cattle-dog pups) together in a colorful supermarket "
        f"with a shopping trolley and shelves. Bluey and Bingo point excitedly while Bandit and Chilli "
        f"shop beside them. Clearly show these grocery items on the shelves or in the trolley: "
        f"{items_text}. Clean shapes, warm colors, no text labels on the items."
    )

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-image",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_modalities=["IMAGE"],
            image_config=types.ImageConfig(aspect_ratio="3:4"),
        ),
    )

    candidates = getattr(response, "candidates", None) or []
    for candidate in candidates:
        content = getattr(candidate, "content", None)
        parts = getattr(content, "parts", None) or []
        for part in parts:
            inline_data = getattr(part, "inline_data", None)
            if inline_data and getattr(inline_data, "data", None):
                return Image.open(io.BytesIO(inline_data.data))
    return None


def start_new_scene():
    st.session_state.seed = random.randint(1, 999999)
    included = random.sample(GROCERY_POOL, 5)
    st.session_state.included_items = included
    pick_question_for_current_scene()


def pick_question_for_current_scene():
    included = st.session_state.included_items
    included_words = {item["word"] for item in included}
    absent_pool = [item for item in GROCERY_POOL if item["word"] not in included_words]

    is_yes = random.choice([True, False])
    if is_yes or not absent_pool:
        st.session_state.is_yes = True
        st.session_state.current_item = random.choice(included)
    else:
        st.session_state.is_yes = False
        st.session_state.current_item = random.choice(absent_pool)


if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.feedback = ""
    start_new_scene()

api_key = get_api_key()

st.markdown(
    f"""
    <div class="card" style="border-color: #F59E0B;">
        <h2 style="margin:0; color:#1E3A8A; font-size:22px;">🐾 Bluey's Supermarket Game</h2>
        <div style="font-size:16px; font-weight:800; color:#D97706;">⭐ Found: {st.session_state.score}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

img = None
if not api_key:
    st.error("`GEMINI_API_KEY` was not found in Streamlit Secrets.")
else:
    included_words_tuple = tuple(item["word"] for item in st.session_state.included_items)
    try:
        with st.spinner("Bluey & Bingo are setting up the shop..."):
            img = generate_supermarket_scene(api_key, st.session_state.seed, included_words_tuple)
    except Exception as exc:
        st.error(f"Could not generate image: {exc}")

if img is not None:
    st.image(img, use_container_width=True)

item = st.session_state.current_item
st.markdown(
    f"""
    <div class="card" style="border-color: #10B981; padding: 12px;">
        <div style="font-size:15px; font-weight:800; color:#4B5563;">IS IT IN THE PICTURE?</div>
        <div style="font-size:44px; line-height:1.1; margin:4px 0;">{item['symbol']}</div>
        <div style="font-size:26px; font-weight:900; color:#1E3A8A;">{item['word']}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

if st.session_state.feedback:
    st.markdown(
        f"<div style='text-align:center; font-size:18px; font-weight:800; color:#047857; margin-bottom:8px;'>{st.session_state.feedback}</div>",
        unsafe_allow_html=True,
    )

col_yes, col_no = st.columns(2)

with col_yes:
    if st.button("✅ YES", key="btn_yes"):
        if st.session_state.is_yes:
            st.session_state.score += 1
            st.session_state.feedback = f"🎉 Wackadoo! {item['word']} is in the shop!"
            st.balloons()
            start_new_scene()
        else:
            st.session_state.feedback = f"👀 Not this time—no {item['word']} here!"
        st.rerun()

with col_no:
    if st.button("❌ NO", key="btn_no"):
        if not st.session_state.is_yes:
            st.session_state.score += 1
            st.session_state.feedback = f"🎉 For real life! No {item['word']} in the shop!"
            st.balloons()
            start_new_scene()
        else:
            st.session_state.feedback = f"👀 Look closer—{item['word']} should be in there!"
        st.rerun()

if st.button("🔄 New Shop Picture", key="btn_new_scene"):
    st.session_state.feedback = ""
    start_new_scene()
    st.rerun()
