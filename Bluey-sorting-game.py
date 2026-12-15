import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Bluey's Supermarket Shopping Game",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="collapsed",
)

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

shopping_game_html = """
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
    background: linear-gradient(180deg, #FFE8A3 0%, #FFF6D6 55%, #D8F3DC 55%, #B7E4C7 100%);
  }

  .app {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100dvh;
    max-width: 520px;
    margin: 0 auto;
    padding: 10px 14px 16px 14px;
    gap: 8px;
  }

  /* Family Header */
  .family-bar {
    background: rgba(255, 255, 255, 0.92);
    border-radius: 22px;
    padding: 8px 12px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border: 3px solid #4895EF;
    box-shadow: 0 4px 0 rgba(0,0,0,0.08);
  }
  .family-avatars {
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .fam-pic {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    object-fit: cover;
    border: 2px solid #FFFFFF;
    box-shadow: 0 2px 4px rgba(0,0,0,0.18);
  }
  .fam-title {
    font-size: 0.95rem;
    font-weight: 900;
    color: #1D3557;
    margin-left: 4px;
  }
  .score-pill {
    background: #FFD166;
    color: #1D3557;
    font-weight: 900;
    font-size: 0.95rem;
    padding: 6px 12px;
    border-radius: 999px;
    box-shadow: 0 3px 0 #E0A800;
  }

  /* Target Item Card (Word + Symbol) */
  .target-card {
    background: #FFFFFF;
    border-radius: 24px;
    padding: 10px 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border: 4px solid #4895EF;
    box-shadow: 0 6px 0 rgba(0,0,0,0.1);
    cursor: pointer;
  }
  .target-left {
    display: flex;
    align-items: center;
    gap: 14px;
  }
  .target-symbol {
    font-size: 3rem;
    line-height: 1;
    background: #F1FAEE;
    padding: 8px 12px;
    border-radius: 18px;
    border: 2px solid #A8DADC;
  }
  .target-label-small {
    font-size: 0.8rem;
    font-weight: 800;
    color: #457B9D;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }
  .target-word {
    font-size: 1.85rem;
    font-weight: 900;
    color: #1D3557;
    line-height: 1.05;
  }
  .speaker-btn {
    background: #4895EF;
    color: white;
    border: none;
    border-radius: 50%;
    width: 46px;
    height: 46px;
    font-size: 1.35rem;
    box-shadow: 0 4px 0 #264682;
    cursor: pointer;
    flex-shrink: 0;
  }
  .speaker-btn:active {
    transform: translateY(3px);
    box-shadow: 0 1px 0 #264682;
  }

  /* Supermarket Shelf Scene */
  .shelf-scene {
    flex-grow: 1;
    background: #FFFDF7;
    border-radius: 26px;
    border: 4px solid #F79432;
    box-shadow: 0 6px 0 rgba(0,0,0,0.1);
    padding: 10px 12px 14px 12px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
    overflow: hidden;
  }
  .shelf-header {
    text-align: center;
    font-size: 0.95rem;
    font-weight: 900;
    color: #B5651D;
    background: #FFE8CC;
    padding: 4px 12px;
    border-radius: 999px;
    align-self: center;
  }
  .shelf-rows {
    display: flex;
    flex-direction: column;
    justify-content: space-around;
    flex-grow: 1;
    gap: 8px;
    margin-top: 6px;
  }
  .shelf-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    align-items: center;
    justify-items: center;
    background: linear-gradient(180deg, transparent 78%, #E6CCB2 78%, #DDB892 100%);
    padding-bottom: 8px;
    border-radius: 12px;
  }
  .shelf-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    background: rgba(255,255,255,0.88);
    border-radius: 18px;
    padding: 6px 8px;
    width: 100%;
    max-width: 130px;
    border: 2px solid #EDE0D4;
    box-shadow: 0 3px 0 rgba(0,0,0,0.06);
  }
  .shelf-emoji {
    font-size: 2.35rem;
    line-height: 1.1;
  }
  .shelf-name {
    font-size: 0.72rem;
    font-weight: 800;
    color: #4A4E69;
    margin-top: 2px;
  }

  .feedback-toast {
    position: absolute;
    top: 44px;
    left: 50%;
    transform: translateX(-50%);
    background: #1D3557;
    color: #FFFFFF;
    font-size: 1rem;
    font-weight: 900;
    padding: 6px 16px;
    border-radius: 999px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.2);
    opacity: 0;
    transition: opacity 0.2s ease;
    pointer-events: none;
    white-space: nowrap;
    z-index: 10;
  }
  .feedback-toast.show {
    opacity: 1;
  }

  /* Big Green YES / Red NO Buttons */
  .answer-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    height: 92px;
    flex-shrink: 0;
  }
  .ans-btn {
    border: 5px solid #FFFFFF;
    border-radius: 26px;
    font-size: 1.65rem;
    font-weight: 900;
    color: #FFFFFF;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    text-shadow: 0 2px 3px rgba(0,0,0,0.25);
    transition: transform 0.1s ease;
  }
  .btn-yes {
    background: #06D6A0;
    box-shadow: 0 7px 0 #049A73;
  }
  .btn-no {
    background: #EF476F;
    box-shadow: 0 7px 0 #B52B4C;
  }
  .ans-btn:active {
    transform: translateY(4px);
  }
  .btn-yes:active {
    box-shadow: 0 3px 0 #049A73;
  }
  .btn-no:active {
    box-shadow: 0 3px 0 #B52B4C;
  }

  #confetti {
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 60;
  }
</style>
</head>
<body>

<canvas id="confetti"></canvas>

<div class="app">
  <!-- Bluey, Bingo, Bandit & Chilli Header -->
  <div class="family-bar">
    <div class="family-avatars">
      <img id="img-bluey" class="fam-pic" alt="Bluey">
      <img id="img-bingo" class="fam-pic" alt="Bingo">
      <img id="img-bandit" class="fam-pic" alt="Bandit">
      <img id="img-chilli" class="fam-pic" alt="Chilli">
      <span class="fam-title">Heeler Shop!</span>
    </div>
    <div class="score-pill" id="score-pill">⭐ 0</div>
  </div>

  <!-- Target Item: Word + Symbol -->
  <div class="target-card" onclick="speakTarget()">
    <div class="target-left">
      <div class="target-symbol" id="target-symbol">🥕</div>
      <div>
        <div class="target-label-small">Is it on the shelf?</div>
        <div class="target-word" id="target-word">CARROTS</div>
      </div>
    </div>
    <button class="speaker-btn" aria-label="Say item name">🔊</button>
  </div>

  <!-- Supermarket Shelves -->
  <div class="shelf-scene">
    <div class="shelf-header">🛒 Bluey, Bingo, Bandit &amp; Chilli's Shelves</div>
    <div class="feedback-toast" id="toast">Wackadoo!</div>
    <div class="shelf-rows" id="shelf-rows"></div>
  </div>

  <!-- Green YES / Red NO -->
  <div class="answer-row">
    <button class="ans-btn btn-yes" onclick="answer(true)">✅ YES</button>
    <button class="ans-btn btn-no" onclick="answer(false)">❌ NO</button>
  </div>
</div>

<script>
  const HEELERS = [
    {
      id: "img-bluey",
      api: "https://api.blueyapi.dev/characters/1",
      fallback: "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='50' fill='%234895EF'/><text x='50' y='68' font-size='52' text-anchor='middle'>🐶</text></svg>"
    },
    {
      id: "img-bingo",
      api: "https://api.blueyapi.dev/characters/2",
      fallback: "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='50' fill='%23F79432'/><text x='50' y='68' font-size='52' text-anchor='middle'>🐕</text></svg>"
    },
    {
      id: "img-bandit",
      api: "https://api.blueyapi.dev/characters/3",
      fallback: "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='50' fill='%232B6CB0'/><text x='50' y='68' font-size='52' text-anchor='middle'>🐾</text></svg>"
    },
    {
      id: "img-chilli",
      api: "https://api.blueyapi.dev/characters/4",
      fallback: "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='50' fill='%23ED8936'/><text x='50' y='68' font-size='52' text-anchor='middle'>🦴</text></svg>"
    }
  ];

  const GROCERY_ITEMS = [
    { word: "CARROTS", symbol: "🥕" },
    { word: "APPLES", symbol: "🍎" },
    { word: "BANANAS", symbol: "🍌" },
    { word: "MILK", symbol: "🥛" },
    { word: "BREAD", symbol: "🍞" },
    { word: "CHEESE", symbol: "🧀" },
    { word: "EGGS", symbol: "🥚" },
    { word: "COOKIE", symbol: "🍪" },
    { word: "STRAWBERRY", symbol: "🍓" },
    { word: "CORN", symbol: "🌽" }
  ];

  let targetItem = GROCERY_ITEMS[0];
  let isPresentOnShelf = true;
  let score = 0;
  let locked = false;

  async function loadHeelerAvatars() {
    for (const h of HEELERS) {
      const el = document.getElementById(h.id);
      el.src = h.fallback;
      try {
        const res = await fetch(h.api);
        const json = await res.json();
        const url = json.response?.data?.imageUrl;
        if (url) el.src = url;
      } catch (e) {
        // Keep fallback silently
      }
    }
  }

  const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
  function playChime(freq, dur = 0.2, delay = 0) {
    if (audioCtx.state === 'suspended') audioCtx.resume();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = 'sine';
    osc.frequency.setValueAtTime(freq, audioCtx.currentTime + delay);
    gain.gain.setValueAtTime(0.28, audioCtx.currentTime + delay);
    gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + delay + dur);
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start(audioCtx.currentTime + delay);
    osc.stop(audioCtx.currentTime + delay + dur);
  }

  function speak(text) {
    if (!('speechSynthesis' in window)) return;
    window.speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.rate = 0.92;
    u.pitch = 1.2;
    window.speechSynthesis.speak(u);
  }

  function speakTarget() {
    speak(`Are there ${targetItem.word.toLowerCase()} in the picture?`);
  }

  function showToast(msg) {
    const t = document.getElementById("toast");
    t.innerText = msg;
    t.classList.add("show");
    setTimeout(() => t.classList.remove("show"), 1300);
  }

  function newRound() {
    locked = false;
    targetItem = GROCERY_ITEMS[Math.floor(Math.random() * GROCERY_ITEMS.length)];
    isPresentOnShelf = Math.random() < 0.5;

    document.getElementById("target-symbol").innerText = targetItem.symbol;
    document.getElementById("target-word").innerText = targetItem.word;

    // Pick 6 shelf items (2 rows of 3)
    const pool = GROCERY_ITEMS.filter(item => item.word !== targetItem.word)
      .sort(() => Math.random() - 0.5)
      .slice(0, isPresentOnShelf ? 5 : 6);

    if (isPresentOnShelf) {
      const insertAt = Math.floor(Math.random() * 6);
      pool.splice(insertAt, 0, targetItem);
    }

    const rowsEl = document.getElementById("shelf-rows");
    rowsEl.innerHTML = "";

    for (let r = 0; r < 2; r++) {
      const rowDiv = document.createElement("div");
      rowDiv.className = "shelf-row";
      for (let c = 0; c < 3; c++) {
        const item = pool[r * 3 + c];
        const card = document.createElement("div");
        card.className = "shelf-item";
        card.innerHTML = `
          <div class="shelf-emoji">${item.symbol}</div>
          <div class="shelf-name">${item.word}</div>
        `;
        card.onclick = () => {
          playChime(587.33, 0.12, 0);
          speak(item.word.toLowerCase());
        };
        rowDiv.appendChild(card);
      }
      rowsEl.appendChild(rowDiv);
    }

    speakTarget();
  }

  function answer(userSaidYes) {
    if (locked) return;
    if (userSaidYes === isPresentOnShelf) {
      locked = true;
      score++;
      document.getElementById("score-pill").innerText = `⭐ ${score}`;
      playChime(523.25, 0.18, 0);
      playChime(659.25, 0.18, 0.1);
      playChime(783.99, 0.35, 0.2);
      const msg = isPresentOnShelf
        ? `Wackadoo! ${targetItem.word} are there!`
        : `For real life! No ${targetItem.word} there!`;
      showToast("🎉 " + msg);
      speak(msg);
      burstConfetti();
      setTimeout(newRound, 1900);
    } else {
      playChime(329.63, 0.18, 0);
      const hint = isPresentOnShelf
        ? `Look closely for ${targetItem.word.toLowerCase()}!`
        : `Hmm, I don't see ${targetItem.word.toLowerCase()}!`;
      showToast("👀 " + hint);
      speak(hint);
    }
  }

  // Confetti
  const canvas = document.getElementById("confetti");
  const ctx = canvas.getContext("2d");
  let particles = [];

  function burstConfetti() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    const colors = ["#06D6A0", "#EF476F", "#FFD166", "#4895EF", "#F79432"];
    for (let i = 0; i < 45; i++) {
      particles.push({
        x: canvas.width / 2,
        y: canvas.height * 0.65,
        vx: (Math.random() - 0.5) * 13,
        vy: (Math.random() - 1.15) * 13,
        color: colors[i % colors.length],
        r: Math.random() * 7 + 4,
        life: 60
      });
    }
  }

  function animateConfetti() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    particles.forEach((p, idx) => {
      p.x += p.vx;
      p.y += p.vy;
      p.vy += 0.42;
      p.life--;
      ctx.fillStyle = p.color;
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fill();
      if (p.life <= 0) particles.splice(idx, 1);
    });
    requestAnimationFrame(animateConfetti);
  }

  loadHeelerAvatars();
  newRound();
  animateConfetti();
</script>
</body>
</html>
"""

components.html(shopping_game_html, height=820)
