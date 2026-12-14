import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Peek-a-Boo! Find Elsa, Moana & Bluey",
    page_icon="🙈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove all Streamlit padding/headers so it fills the mobile screen cleanly
st.markdown("""
<style>
    #MainMenu, footer, header {visibility: hidden;}
    .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    iframe {
        display: block;
        width: 100vw;
        height: 100vh;
        border: none;
    }
</style>
""", unsafe_allow_html=True)

mobile_game_html = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
  * {
    box-sizing: border-box;
    user-select: none;
    -webkit-user-select: none;
    -webkit-tap-highlight-color: transparent;
  }
  html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, 'Comic Sans MS', 'Arial Rounded MT Bold', sans-serif;
    background: linear-gradient(180deg, #6EC6FF 0%, #B3E5FC 65%, #81C784 65%, #66BB6A 100%);
  }

  .app-shell {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100dvh;
    padding: 14px 16px 20px 16px;
    max-width: 500px;
    margin: 0 auto;
  }

  /* Top Target Banner */
  .top-card {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 26px;
    padding: 12px 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 6px 0 rgba(0,0,0,0.12);
    border: 4px solid #FFFFFF;
  }
  .target-info {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .target-avatar {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    object-fit: cover;
    border: 3px solid #4895EF;
    background: #E0F4FF;
  }
  .prompt-title {
    font-size: 1.45rem;
    font-weight: 900;
    color: #1D3557;
    margin: 0;
    line-height: 1.15;
  }
  .prompt-sub {
    font-size: 0.95rem;
    color: #457B9D;
    font-weight: 700;
    margin-top: 2px;
  }
  .sound-btn {
    background: #FFD166;
    border: none;
    border-radius: 50%;
    width: 50px;
    height: 50px;
    font-size: 1.5rem;
    box-shadow: 0 4px 0 #E0A800;
    cursor: pointer;
    flex-shrink: 0;
  }
  .sound-btn:active {
    transform: translateY(3px);
    box-shadow: 0 1px 0 #E0A800;
  }

  /* 2x2 Mobile Hiding Spots Grid */
  .grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    grid-template-rows: 1fr 1fr;
    gap: 14px;
    flex-grow: 1;
    margin: 16px 0;
  }

  .spot {
    position: relative;
    border-radius: 28px;
    border: 5px solid #FFFFFF;
    box-shadow: 0 8px 0 rgba(0,0,0,0.16);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    overflow: hidden;
    transition: transform 0.15s ease;
  }
  .spot:active {
    transform: scale(0.94);
  }

  .spot-cover {
    font-size: 4.4rem;
    transition: transform 0.3s ease, opacity 0.3s ease;
    filter: drop-shadow(0 6px 6px rgba(0,0,0,0.18));
  }
  .spot-label {
    color: white;
    font-weight: 800;
    font-size: 1.1rem;
    margin-top: 6px;
    text-shadow: 0 2px 4px rgba(0,0,0,0.3);
  }

  .revealed-img {
    width: 82%;
    height: 82%;
    object-fit: cover;
    border-radius: 20px;
    border: 4px solid white;
    animation: popUp 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
  }
  .revealed-decoy {
    font-size: 4.5rem;
    animation: popUp 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
  }
  .decoy-text {
    font-size: 1rem;
    font-weight: 800;
    color: white;
    background: rgba(0,0,0,0.28);
    padding: 3px 10px;
    border-radius: 12px;
    margin-top: 4px;
  }

  @keyframes popUp {
    0% { transform: scale(0.2); opacity: 0; }
    100% { transform: scale(1); opacity: 1; }
  }
  @keyframes wobble {
    0%, 100% { transform: rotate(0deg); }
    25% { transform: rotate(-6deg); }
    75% { transform: rotate(6deg); }
  }
  .wobble {
    animation: wobble 0.35s ease;
  }

  /* Bottom Score & Character Switcher */
  .bottom-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: rgba(255,255,255,0.9);
    padding: 10px 16px;
    border-radius: 22px;
    font-weight: 800;
    color: #1D3557;
    font-size: 1.1rem;
  }
  .next-btn {
    background: #06D6A0;
    color: white;
    border: none;
    padding: 10px 18px;
    border-radius: 16px;
    font-size: 1.05rem;
    font-weight: 900;
    box-shadow: 0 4px 0 #049A73;
    cursor: pointer;
  }

  #confetti {
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 50;
  }
</style>
</head>
<body>

<canvas id="confetti"></canvas>

<div class="app-shell">
  <!-- Top Prompt -->
  <div class="top-card" onclick="sayPrompt()">
    <div class="target-info">
      <img id="target-avatar" class="target-avatar" src="" alt="Character">
      <div>
        <div class="prompt-title" id="prompt-title">Where is Elsa?</div>
        <div class="prompt-sub" id="prompt-sub">Tap a hiding spot!</div>
      </div>
    </div>
    <button class="sound-btn" aria-label="Repeat Voice">🔊</button>
  </div>

  <!-- 2x2 Hiding Spots -->
  <div class="grid" id="grid"></div>

  <!-- Bottom Bar -->
  <div class="bottom-bar">
    <span id="stars">⭐ Found: 0</span>
    <button class="next-btn" onclick="newRound()">Next Friend ➡️</button>
  </div>
</div>

<script>
  // Public Disney & Bluey APIs + instant SVG data-URI backups
  const CHARACTERS = [
    {
      name: "Elsa",
      api: "https://api.disneyapi.dev/character?name=Elsa",
      type: "disney",
      fallback: "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'><rect width='200' height='200' fill='%2348CAE4'/><text x='100' y='125' font-size='100' text-anchor='middle'>👸🏼</text></svg>"
    },
    {
      name: "Moana",
      api: "https://api.disneyapi.dev/character?name=Moana",
      type: "disney",
      fallback: "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'><rect width='200' height='200' fill='%23F4A261'/><text x='100' y='125' font-size='100' text-anchor='middle'>🌺</text></svg>"
    },
    {
      name: "Bluey",
      api: "https://api.blueyapi.dev/characters/1",
      type: "bluey",
      fallback: "data:image/svg+xml;utf8,<svg xmlns='
