import io
import random
import requests
from PIL import Image, ImageOps
import streamlit as st

st.set_page_config(
    page_title="Character Puzzle!",
    page_icon="🧩",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --- CLEAN, TODDLER-FRIENDLY STYLING ---
st.markdown("""
<style>
    #MainMenu, footer, header {visibility: hidden;}
    .stApp {
        background: linear-gradient(180deg, #A2D2FF 0%, #E0F4FF 100%);
    }
    div.stButton > button {
        width: 100%;
        height: 68px;
        font-size: 22px !important;
        font-weight: 800 !important;
        border-radius: 18px !important;
        border: 4px solid #FFFFFF !important;
        box-shadow: 0 5px 0 rgba(0,0,0,0.12) !important;
    }
    .banner {
        background: white;
        padding: 14px 20px;
        border-radius: 24px;
        text-align: center;
        border: 4px solid #4895EF;
        margin-bottom: 12px;
    }
</style>
""", unsafe_allow_html=True)

# --- CHARACTER SOURCES (Public Disney & Bluey APIs + Safe Fallbacks) ---
CHARACTERS = {
    "❄️ Elsa": {
        "api": "https://api.disneyapi.dev/character?name=Elsa",
        "type": "disney",
        "color": "#48CAE4",
    },
    "🌊 Moana": {
        "api": "https://api.disneyapi.dev/character?name=Moana",
        "type": "disney",
        "color": "#F4A261",
    },
    "⛄ Olaf": {
        "api": "https://api.disneyapi.dev/character?name=Olaf",
        "type": "disney",
        "color": "#90E0EF",
    },
    "🐾 Bluey": {
        "api": "https://api.blueyapi.dev/characters/1",
        "type": "bluey",
        "color": "#4895EF",
    },
    "🧡 Bingo": {
        "api": "https://api.blueyapi.dev/characters/2",
        "type": "bluey",
        "color": "#F79432",
    },
}

@st.cache_data(ttl=86400)
def fetch_character_image(char_key: str) -> Image.Image:
    """Fetches character image from Disney API or Bluey API and crops to a clean square."""
    info = CHARACTERS[char_key]
    img_url = None
    try:
        res = requests.get(info["api"], timeout=6).json()
        if info["type"] == "disney":
            data = res.get("data", [])
            if isinstance(data, list) and data:
                # Pick first match with a valid imageUrl
                for item in data:
                    if item.get("imageUrl"):
                        img_url = item["imageUrl"]
                        break
            elif isinstance(data, dict):
                img_url = data.get("imageUrl")
        else:
            data = res.get("response", {}).get("data", {})
            img_url = data.get("imageUrl")

        if img_url:
            img_bytes = requests.get(img_url, timeout=6).content
            img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
            return ImageOps.fit(img, (500, 500), method=Image.Resampling.LANCZOS)
    except Exception:
        pass

    # Fallback colorful card if an API is temporarily unreachable
    fallback = Image.new("RGB", (500, 500), info["color"])
    return fallback

def slice_into_4_tiles(img: Image.Image) -> list[Image.Image]:
    """Slices a 500x500 image into 4 quadrants: [Top-Left, Top-Right, Bottom-Left, Bottom-Right]."""
    w, h = img.size
    hw, hh = w // 2, h // 2
    boxes = [
        (0, 0, hw, hh),      # 0: Top-Left
        (hw, 0, w, hh),      # 1: Top-Right
        (0, hh, hw, h),      # 2: Bottom-Left
        (hw, hh, w, h),      # 3: Bottom-Right
    ]
    tiles = []
    for box in boxes:
        tile = img.crop(box)
        # Add white puzzle border so pieces are clearly separated
        tile = ImageOps.expand(tile, border=6, fill="white")
        tiles.append(tile)
    return tiles

def start_new_puzzle(char_key: str):
    st.session_state.selected_char = char_key
    # Create a scrambled order that isn't already solved [0, 1, 2, 3]
    order = [0, 1, 2, 3]
    while order == [0, 1, 2, 3]:
        random.shuffle(order)
    st.session_state.order = order
    st.session_state.picked_slot = None
    st.session_state.solved_celebrated = False

# --- INITIALIZE SESSION STATE ---
if "order" not in st.session_state:
    start_new_puzzle("❄️ Elsa")

# --- CHARACTER PICKER BAR (TOP) ---
st.markdown(
    f"""
    <div class="banner">
        <h2 style="margin:0; color:#1D3557;">🧩 Put {st.session_state.selected_char} Back Together!</h2>
        <p style="margin:4px 0 0 0; color:#457B9D; font-size:18px;">Tap two puzzle pieces to swap them!</p>
    </div>
    """,
    unsafe_allow_html=True,
)

picker_cols = st.columns(len(CHARACTERS))
for idx, char_name in enumerate(CHARACTERS.keys()):
    with picker_cols[idx]:
        if st.button(char_name, key=f"pick_{char_name}"):
            start_new_puzzle(char_name)
            st.rerun()

st.write("")

# --- LOAD & SLICE IMAGE ---
full_img = fetch_character_image(st.session_state.selected_char)
tiles = slice_into_4_tiles(full_img)
is_solved = st.session_state.order == [0, 1, 2, 3]

# --- DISPLAY PUZZLE ---
if is_solved:
    if not st.session_state.solved_celebrated:
        st.balloons()
        st.session_state.solved_celebrated = True

    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        st.image(full_img, use_container_width=True)
        st.markdown(
            f"<h2 style='text-align:center; color:#1D3557;'>🎉 Yay! You fixed {st.session_state.selected_char}!</h2>",
            unsafe_allow_html=True,
        )
        if st.button("🔄 Play Again!", key="play_again"):
            start_new_puzzle(st.session_state.selected_char)
            st.rerun()
else:
    # 2x2 Grid of Puzzle Pieces
    for row in range(2):
        _, c1, c2, _ = st.columns([0.5, 2, 2, 0.5])
        for col_idx, col in enumerate([c1, c2]):
            slot = row * 2 + col_idx
            tile_id = st.session_state.order[slot]
            is_selected = st.session_state.picked_slot == slot

            with col:
                st.image(tiles[tile_id], use_container_width=True)
                btn_label = "✨ Selected!" if is_selected else "👆 Tap to Move"
                if st.button(btn_label, key=f"tile_{slot}"):
                    if st.session_state.picked_slot is None:
                        st.session_state.picked_slot = slot
                    elif st.session_state.picked_slot == slot:
                        st.session_state.picked_slot = None
                    else:
                        # Swap the two tiles
                        first = st.session_state.picked_slot
                        st.session_state.order[first], st.session_state.order[slot] = (
                            st.session_state.order[slot],
                            st.session_state.order[first],
                        )
                        st.session_state.picked_slot = None
                    st.rerun()
