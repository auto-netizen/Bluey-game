import io
import random
import streamlit as st
from PIL import Image, ImageDraw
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
        .block-container {
            padding: 0.5rem 0.75rem 1.5rem 0.75rem !important;
            max-width: 500px !important;
        }

        /* Keep YES/NO columns side by side even on small mobile screens */
        [data-testid="stHorizontalBlock"] {
            flex-direction: row !important;
            flex-wrap: nowrap !important;
            gap: 12px !important;
        }
        [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
            width: 50% !important;
            min-width: 0 !important;
            flex: 1 1 50% !important;
        }

        div.stButton > button {
            width: 100%;
            height: 74px;
            font-size: 22px !important;
            font-weight: 900 !important;
            border-radius: 20px !important;
            border: 4px solid #FFFFFF !important;
            box-shadow: 0 5px 0 rgba(0,0,0,0.15) !important;
            color: #FFFFFF !important;
        }

        /* Green YES button */
        .st-key-btn_yes button {
            background-color: #10B981 !important;
            border-color: #FFFFFF !important;
            box-shadow: 0 5px 0 #047857 !important;
        }
        .st-key-btn_yes button:hover {
            background-color: #059669 !important;
        }

        /* Red NO button */
        .st-key-btn_no button {
            background-color: #EF4444 !important;
            border-color: #FFFFFF !important;
            box-shadow: 0 5px 0 #B91C1C !important;
        }
        .st-key-btn_no button:hover {
            background-color: #DC2626 !important;
        }

        /* Neutral New Picture button */
        .st-key-btn_new_scene button {
            background-color: #38BDF8 !important;
            box-shadow: 0 5px 0 #0284C7 !important;
            margin-top: 8px;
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


def make_fallback_shelf_image(included_items: list[dict]) -> Image.Image:
    """Fallback supermarket shelf card when API quota is reached."""
    img = Image.new("RGB", (600, 720), "#FFF8E7")
    draw = ImageDraw.Draw(img)

    draw.rectangle([20, 20, 580, 110], fill="#4895EF", outline="#FFFFFF", width=4)
    draw.text((95, 52), "HEELER FAMILY SUPERMARKET", fill="#FFFFFF")

    for y_shelf in (320, 560):
        draw.rectangle([40, y_shelf, 560, y_shelf + 22], fill="#D4A373")

    positions = [
        (120, 235), (300, 235), (480, 235),
        (180, 475), (420, 475),
    ]
    for idx, item in enumerate(included_items[: len(positions)]):
        x, y = positions[idx]
        draw.rounded_rectangle([x - 65, y - 45, x + 65, y + 55], radius=16, fill="#FFFFFF", outline="#90E0EF", width=3)
        draw.text((x - 42, y - 8), item["word"], fill="#1D3557")

    draw.text((135, 635), "Bluey, Bingo, Bandit & Chilli are shopping!", fill="#264682")
    return img


@st.cache_data(show_spinner=False)
def generate_supermarket_scene(api_key: str, seed: int, included_words: tuple[str, ...]) -> tuple[bytes | None, bool]:
    client = genai.Client(api_key=api_key)
    items_text = ", ".join(included_words)

    prompt = (
        f"Seed {seed}: Bright, cheerful children's storybook cartoon illustration of Bluey, Bingo, "
        f"Bandit, and Chilli (four blue and orange cattle-dog pups) together in a colorful supermarket "
        f"with a shopping trolley and shelves. Bluey and Bingo point excitedly while Bandit and Chilli "
        f"shop beside them. Clearly show these grocery items on the shelves or in the trolley: "
        f"{items_text}. Clean shapes, warm colors, no text labels on the items."
    )

    try:
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite-image",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE"],
                image_config=types.ImageConfig(aspect_ratio="3:4"),
            ),
        )
        for candidate in getattr(response, "candidates", None) or []:
            content = getattr(candidate, "content", None)
            for part in getattr(content, "parts", None) or []:
                inline_data = getattr(part, "inline_data", None)
                if inline_data and getattr(inline_data, "data", None):
                    return bytes(inline_data.data), False
        return None, False
    except Exception as exc:
        msg = str(exc)
        if "RESOURCE_EXHAUSTED" in msg or "quota" in msg.lower():
            return None, True
        raise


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


def start_new_scene():
    st.session_state.seed = random.randint(1, 999999)
    st.session_state.included_items = random.sample(GROCERY_POOL, 5)
    st.session_state.questions_on_scene = 0
    pick_question_for_current_scene()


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
quota_hit = False

if not api_key:
    st.error("`GEMINI_API_KEY` was not found in Streamlit Secrets.")
else:
    included_words_tuple = tuple(item["word"] for item in st.session_state.included_items)
    try:
        with st.spinner("Loading supermarket scene..."):
            img_bytes, quota_hit = generate_supermarket_scene(
                api_key, st.session_state.seed, included_words_tuple
            )
        if img_bytes:
            img = Image.open(io.BytesIO(img_bytes))
        elif quota_hit:
            img = make_fallback_shelf_image(st.session_state.included_items)
    except Exception as exc:
        st.error(f"Could not generate image: {exc}")

if quota_hit:
    st.info("Daily AI image limit reached—using backup supermarket shelves for now.")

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
            st.session_state.questions_on_scene += 1
            if st.session_state.questions_on_scene >= 5:
                start_new_scene()
            else:
                pick_question_for_current_scene()
        else:
            st.session_state.feedback = f"👀 Not this time—no {item['word']} here!"
        st.rerun()

with col_no:
    if st.button("❌ NO", key="btn_no"):
        if not st.session_state.is_yes:
            st.session_state.score += 1
            st.session_state.feedback = f"🎉 For real life! No {item['word']} in the shop!"
            st.balloons()
            st.session_state.questions_on_scene += 1
            if st.session_state.questions_on_scene >= 5:
                start_new_scene()
            else:
                pick_question_for_current_scene()
        else:
            st.session_state.feedback = f"👀 Look closer—{item['word']} should be in there!"
        st.rerun()

if st.button("🔄 New Shop Picture", key="btn_new_scene"):
    st.session_state.feedback = ""
    start_new_scene()
    st.rerun()
