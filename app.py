import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import base64
import json
import re
import mimetypes

# ============================================================
# THE LITTLE UNIVERSE — CHRISTMAS SURPRISE
# ============================================================

st.set_page_config(
    page_title="A Christmas Surprise ✦",
    page_icon="🎄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE = Path(__file__).resolve().parent
YOUTUBE_ID = "03OfsDmffmM"
PHOTO_COUNT = 12


def find_photos():
    found = {}

    for path in BASE.rglob("*"):
        if not path.is_file():
            continue

        match = re.match(
            r"^photo0*(\d+)\.jpg\.jpeg$",
            path.name,
            re.IGNORECASE
        )

        if match:
            number = int(match.group(1))
            if 1 <= number <= PHOTO_COUNT:
                found[number] = path

    photos = []

    for number in range(1, PHOTO_COUNT + 1):
        path = found.get(number)

        if path:
            try:
                raw = path.read_bytes()
                encoded = base64.b64encode(raw).decode("utf-8")
                mime = mimetypes.guess_type(path.name)[0] or "image/jpeg"

                photos.append({
                    "number": number,
                    "src": f"data:{mime};base64,{encoded}",
                    "name": path.name
                })

            except Exception:
                photos.append({
                    "number": number,
                    "src": "",
                    "name": path.name
                })

        else:
            photos.append({
                "number": number,
                "src": "",
                "name": f"photo{number:02d}.jpg.jpeg"
            })

    return photos


PHOTOS = find_photos()
PHOTO_JSON = json.dumps(PHOTOS)

# ============================================================
# HTML EXPERIENCE
# ============================================================

page = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700&family=DM+Sans:wght@300;400;500;600&family=Great+Vibes&display=swap');

:root {
    --gold: #e9c985;
    --pale: #fff1d0;
    --purple: #a98bff;
    --pink: #ffb9d4;
    --night: #08091c;
}

* {
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    margin: 0;
    color: #fff;
    font-family: 'DM Sans', sans-serif;
    background:
        radial-gradient(ellipse at 15% 15%, #28205b 0%, transparent 38%),
        radial-gradient(ellipse at 85% 75%, #301747 0%, transparent 40%),
        linear-gradient(145deg, #08091c, #11102b 50%, #09091c);
    overflow-x: hidden;
}

button {
    font-family: inherit;
}

#universe {
    position: relative;
    min-height: 100vh;
    overflow: hidden;
}

#starfield {
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    overflow: hidden;
}

.star {
    position: absolute;
    width: 2px;
    height: 2px;
    border-radius: 50%;
    background: white;
    opacity: .6;
    animation: twinkle 3s infinite ease-in-out;
}

@keyframes twinkle {
    0%,100% { opacity: .15; transform: scale(.7); }
    50% { opacity: 1; transform: scale(1.6); }
}

.nebula {
    position: fixed;
    width: 420px;
    height: 420px;
    border-radius: 50%;
    filter: blur(100px);
    opacity: .14;
    pointer-events: none;
    animation: drift 16s infinite alternate ease-in-out;
}

.nebula.one {
    background: #8e5bff;
    top: 10%;
    left: -180px;
}

.nebula.two {
    background: #d44b9b;
    bottom: -150px;
    right: -160px;
    animation-delay: -7s;
}

@keyframes drift {
    from { transform: translate(0,0) scale(.9); }
    to { transform: translate(100px,-60px) scale(1.25); }
}

.content {
    position: relative;
    z-index: 2;
    width: min(1100px, 94%);
    margin: auto;
    padding: 35px 0 80px;
}

.topline {
    text-align: center;
    color: var(--gold);
    letter-spacing: 5px;
    font-size: 10px;
    text-transform: uppercase;
    margin-bottom: 32px;
}

.screen {
    display: none;
    animation: screenIn 1s ease both;
}

.screen.active {
    display: block;
}

@keyframes screenIn {
    from { opacity: 0; transform: translateY(25px); }
    to { opacity: 1; transform: translateY(0); }
}

/* OPENING */

.hero {
    min-height: 650px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 40px 15px;
}

.christmas-date {
    color: var(--gold);
    letter-spacing: 6px;
    font-size: 12px;
    margin-bottom: 28px;
}

.snowflake {
    font-size: 42px;
    color: #e6d9ff;
    animation: snowFloat 4s ease-in-out infinite;
    margin-bottom: 20px;
}

@keyframes snowFloat {
    0%,100% { transform: translateY(0) rotate(0); }
    50% { transform: translateY(-15px) rotate(15deg); }
}

.hero h1 {
    font-family: 'Cinzel', serif;
    font-weight: 400;
    font-size: clamp(36px, 7vw, 76px);
    line-height: 1.2;
    letter-spacing: 2px;
    margin: 0;
    background: linear-gradient(110deg, #fff4d8, #e4c5ff, #fff);
    -webkit-background-clip: text;
    color: transparent;
    text-shadow: 0 0 45px rgba(210,180,255,.15);
}

.hero .subtitle {
    max-width: 510px;
    color: #c8c2dc;
    line-height: 1.9;
    font-size: 14px;
    margin: 24px auto 32px;
}

.orbit {
    width: 180px;
    height: 180px;
    border: 1px solid rgba(230,210,255,.25);
    border-radius: 50%;
    position: relative;
    margin: 15px auto 35px;
    animation: orbitSpin 22s linear infinite;
}

.orbit::before {
    content: "✦";
    color: var(--gold);
    font-size: 55px;
    position: absolute;
    inset: 0;
    display: grid;
    place-items: center;
    animation: orbitSpin 22s linear infinite reverse;
}

.orbit::after {
    content: "";
    position: absolute;
    width: 13px;
    height: 13px;
    background: #d7b7ff;
    border-radius: 50%;
    top: 16px;
    left: 23px;
    box-shadow: 0 0 25px #c4a0ff;
}

@keyframes orbitSpin {
    to { transform: rotate(360deg); }
}

.main-button {
    border: 1px solid rgba(239,213,164,.8);
    border-radius: 50px;
    padding: 15px 35px;
    background: linear-gradient(120deg, rgba(183,140,255,.22), rgba(233,201,133,.13));
    color: #fff1d0;
    letter-spacing: 2px;
    font-size: 11px;
    cursor: pointer;
    transition: .35s;
    box-shadow: 0 0 30px rgba(184,145,255,.12);
}

.main-button:hover {
    transform: translateY(-4px);
    background: rgba(194,157,255,.3);
    box-shadow: 0 0 35px rgba(194,157,255,.3);
}

.tiny-note {
    color: #77728f;
    font-size: 11px;
    margin-top: 18px;
}

/* GAME */

.game-heading {
    text-align: center;
    padding: 38px 10px 22px;
}

.eyebrow {
    color: var(--gold);
    font-size: 10px;
    letter-spacing: 5px;
    text-transform: uppercase;
}

.game-heading h2 {
    font-family: 'Cinzel', serif;
    font-size: clamp(28px,5vw,44px);
    font-weight: 400;
    margin: 15px 0 10px;
}

.game-heading p {
    color: #bdb6d4;
    font-size: 13px;
    line-height: 1.7;
}

.game-panel {
    width: min(540px, 100%);
    margin: 25px auto 0;
    padding: 22px;
    border: 1px solid rgba(221,201,255,.2);
    border-radius: 24px;
    background: rgba(20,18,49,.72);
    box-shadow: 0 25px 90px rgba(0,0,0,.3);
    backdrop-filter: blur(14px);
}

.stats {
    display: flex;
    justify-content: space-around;
    gap: 10px;
    margin-bottom: 20px;
}

.stat {
    text-align: center;
    flex: 1;
    padding: 12px 5px;
    border-radius: 14px;
    background: rgba(255,255,255,.045);
    border: 1px solid rgba(255,255,255,.07);
}

.stat small {
    display: block;
    color: #a8a0c3;
    font-size: 9px;
    letter-spacing: 2px;
    margin-bottom: 7px;
}

.stat strong {
    color: var(--gold);
    font-family: 'Cinzel', serif;
    font-size: 23px;
}

.goal-line {
    text-align: center;
    font-size: 12px;
    color: #d9d2ec;
    margin: 0 0 15px;
}

.progress-track {
    height: 7px;
    border-radius: 20px;
    background: rgba(255,255,255,.1);
    overflow: hidden;
    margin-bottom: 18px;
}

.progress-fill {
    width: 0%;
    height: 100%;
    border-radius: 20px;
    background: linear-gradient(90deg, #a78bfa, #f3c6df, #f3d28d);
    transition: width .4s;
}

#board {
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    gap: 6px;
    width: 100%;
    aspect-ratio: 1 / 1;
    padding: 9px;
    border-radius: 17px;
    background:
        linear-gradient(135deg, rgba(164,135,255,.15), rgba(255,255,255,.025));
    border: 1px solid rgba(255,255,255,.1);
}

.tile {
    border: 1px solid rgba(255,255,255,.12);
    border-radius: 12px;
    background: linear-gradient(145deg, rgba(255,255,255,.12), rgba(255,255,255,.025));
    display: grid;
    place-items: center;
    font-size: clamp(19px, 4vw, 30px);
    cursor: pointer;
    user-select: none;
    min-width: 0;
    min-height: 0;
    transition: transform .16s, border .16s, background .16s;
    text-shadow: 0 2px 10px rgba(0,0,0,.3);
    -webkit-tap-highlight-color: transparent;
}

.tile:hover {
    transform: scale(1.06);
    background: rgba(255,255,255,.14);
}

.tile.selected {
    border: 2px solid #ffe4a8;
    background: rgba(235,201,133,.23);
    transform: scale(.91);
    box-shadow: 0 0 20px rgba(255,218,151,.35);
}

.tile.clearing {
    animation: popAway .25s ease forwards;
}

@keyframes popAway {
    0% { transform: scale(1); opacity: 1; }
    100% { transform: scale(.1) rotate(90deg); opacity: 0; }
}

.game-help {
    text-align: center;
    color: #938ba9;
    font-size: 11px;
    line-height: 1.7;
    margin: 17px 0 5px;
}

.game-message {
    min-height: 23px;
    text-align: center;
    color: var(--gold);
    font-size: 12px;
    margin-top: 10px;
}

.reset-row {
    text-align: center;
    margin-top: 14px;
}

.small-button {
    border: 1px solid rgba(255,255,255,.18);
    background: rgba(255,255,255,.05);
    color: #cfc6e8;
    border-radius: 30px;
    padding: 9px 18px;
    font-size: 10px;
    letter-spacing: 1px;
    cursor: pointer;
}

/* WIN */

.win-screen {
    text-align: center;
    padding: 90px 15px 100px;
}

.win-star {
    font-size: 75px;
    animation: winPulse 1.5s infinite ease-in-out;
}

@keyframes winPulse {
    0%,100% { transform: scale(1); filter: drop-shadow(0 0 10px #d7baff); }
    50% { transform: scale(1.2); filter: drop-shadow(0 0 30px #f3d28d); }
}

.win-screen h2 {
    font-family: 'Cinzel', serif;
    font-weight: 400;
    font-size: clamp(32px,6vw,55px);
    color: #f5dfb2;
    margin: 20px 0;
}

.win-screen p {
    color: #c7bfdc;
    line-height: 1.9;
    font-size: 14px;
}

/* LETTER REVEAL */

.reveal-heading {
    text-align: center;
    padding: 55px 10px 20px;
}

.reveal-heading .eyebrow {
    margin-bottom: 15px;
}

.reveal-heading h2 {
    font-family: 'Cinzel', serif;
    font-weight: 400;
    font-size: clamp(28px,5vw,46px);
    margin: 0;
    color: #f5e4c5;
}

.reveal-heading p {
    color: #b9b0ce;
    font-size: 12px;
    margin-top: 13px;
}

/* MEMORY STAGE */

.memory-stage {
    width: min(1000px, 100%);
    min-height: 1000px;
    margin: 15px auto 0;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 30px 0;
}

.letter {
    width: min(570px, 76%);
    position: relative;
    z-index: 4;
    padding: 48px clamp(22px,5vw,55px);
    border-radius: 5px;
    color: #3a2d40;
    background:
        radial-gradient(circle at 10% 10%, rgba(255,255,255,.9), transparent 40%),
        linear-gradient(145deg, #fff7e9, #f0dfd1 65%, #f8eadc);
    box-shadow: 0 25px 90px rgba(0,0,0,.5), 0 0 50px rgba(233,201,133,.15);
    transform: scale(.85);
    opacity: 0;
    animation: letterOpen 1.2s .25s forwards;
}

@keyframes letterOpen {
    0% { transform: scale(.65) rotateY(-15deg); opacity: 0; }
    100% { transform: scale(1) rotateY(0); opacity: 1; }
}

.letter::before {
    content: "";
    position: absolute;
    inset: 10px;
    border: 1px solid rgba(128,91,85,.22);
    pointer-events: none;
}

.letter-top {
    text-align: center;
    color: #a27a68;
    letter-spacing: 4px;
    font-size: 9px;
    margin-bottom: 25px;
}

.letter h3 {
    font-family: 'Great Vibes', cursive;
    text-align: center;
    font-size: clamp(37px,6vw,54px);
    font-weight: 400;
    color: #855a69;
    margin: 0 0 23px;
}

.letter p {
    font-size: 13px;
    line-height: 2;
    color: #51434d;
    margin: 0 0 15px;
}

.letter .signoff {
    font-family: 'Great Vibes', cursive;
    color: #925d75;
    font-size: 31px;
    text-align: right;
    margin-top: 22px;
}

.letter .date-inside {
    text-align: center;
    color: #a27a68;
    font-size: 10px;
    letter-spacing: 3px;
    margin-top: 25px;
}

/* CIRCULAR FLOATING PHOTOS */

.photo-orbit {
    position: absolute;
    inset: 0;
    z-index: 5;
    pointer-events: none;
}

/* Each photo keeps its own natural image proportions. */
.memory-photo {
    position: absolute;
    width: clamp(76px, 8.5vw, 94px);
    height: auto;
    padding: 6px 6px 23px;
    background: #fffaf2;
    border-radius: 3px;
    box-shadow: 0 12px 35px rgba(0,0,0,.4);
    opacity: 0;
    animation:
        photoAppear .9s forwards,
        photoFloat 5s ease-in-out infinite;
    animation-delay:
        var(--delay),
        calc(var(--delay) + .9s);
    pointer-events: auto;
    overflow: hidden;
}

.memory-photo img {
    display: block;
    width: 100%;
    height: auto;
    max-height: 125px;
    object-fit: contain;
    object-position: center;
    background: #eee7e8;
}

.memory-photo .photo-number {
    position: absolute;
    bottom: 5px;
    left: 0;
    right: 0;
    color: #6b5a60;
    font-size: 8px;
    text-align: center;
    letter-spacing: 1px;
}

.memory-photo:hover {
    z-index: 10;
    transform: translate(-50%,-50%) scale(1.12) rotate(0deg) !important;
}

@keyframes photoAppear {
    from { opacity: 0; filter: blur(5px); }
    to { opacity: 1; filter: blur(0); }
}

@keyframes photoFloat {
    0%,100% { margin-top: 0; }
    50% { margin-top: -13px; }
}

.no-photo {
    width: 100%;
    height: 75px;
    display: grid;
    place-items: center;
    background: #e8d9e3;
    color: #8a6a7c;
    font-size: 20px;
}

.music-note {
    text-align: center;
    color: #c5b8dc;
    font-size: 11px;
    margin: 5px 0 40px;
}

#musicPlayer {
    position: fixed;
    width: 1px;
    height: 1px;
    left: -10px;
    bottom: -10px;
    opacity: .01;
    pointer-events: none;
}

.footer {
    text-align: center;
    padding: 50px 10px 20px;
    color: #827b9a;
    font-size: 10px;
    letter-spacing: 2px;
}

/* CONFETTI */

.confetti {
    position: fixed;
    z-index: 20;
    top: -20px;
    width: 7px;
    height: 12px;
    pointer-events: none;
    animation: confettiFall 4s linear forwards;
}

@keyframes confettiFall {
    to {
        transform: translateY(110vh) rotate(800deg);
        opacity: 0;
    }
}

/* TABLET + MOBILE */

@media(max-width:800px) {
    .content {
        width: 94%;
        padding-top: 25px;
    }

    .hero {
        min-height: 600px;
    }

    .game-panel {
        padding: 12px;
        border-radius: 18px;
    }

    #board {
        gap: 4px;
        padding: 6px;
    }

    .tile {
        border-radius: 8px;
        font-size: clamp(18px, 6vw, 27px);
    }

    /*
       Keep the circular orbit on mobile.
       Smaller photos make room around the letter.
    */

    .memory-stage {
        min-height: 1050px;
        padding: 25px 0;
    }

    .letter {
        width: 76%;
        padding: 35px 18px;
    }

    .letter p {
        font-size: 11px;
        line-height: 1.85;
    }

    .letter h3 {
        font-size: 39px;
    }

    .photo-orbit {
        position: absolute;
        inset: 0;
        display: block;
        width: 100%;
        margin: 0;
        pointer-events: none;
    }

    .memory-photo {
        width: clamp(38px, 10vw, 58px);
        padding: 4px 4px 17px;
        height: auto;
        max-width: none;
        animation:
            photoAppear .8s forwards,
            mobileFloat 4s ease-in-out infinite;
        animation-delay:
            var(--delay),
            calc(var(--delay) + .8s);
    }

    .memory-photo img {
        width: 100%;
        height: auto;
        max-height: 65px;
        object-fit: contain;
    }

    .memory-photo .photo-number {
        font-size: 6px;
        bottom: 4px;
    }

    .memory-photo:hover {
        transform: translate(-50%,-50%) scale(1.08) rotate(0deg) !important;
    }

    @keyframes mobileFloat {
        0%,100% { margin-top: 0; }
        50% { margin-top: -7px; }
    }

    .reveal-heading {
        padding-top: 40px;
    }
}

@media(max-width:380px) {
    .memory-stage {
        min-height: 1000px;
    }

    .letter {
        width: 75%;
        padding: 30px 15px;
    }

    .letter p {
        font-size: 10px;
    }

    .memory-photo {
        width: 38px;
        padding: 3px 3px 16px;
    }
}

@media(prefers-reduced-motion:reduce) {
    *, *::before, *::after {
        animation-duration: .01ms !important;
        animation-iteration-count: 1 !important;
        scroll-behavior: auto !important;
    }
}
</style>
</head>

<body>
<div id="universe">

<div id="starfield"></div>
<div class="nebula one"></div>
<div class="nebula two"></div>

<div class="content">

<div class="topline">A small universe made just for you</div>

<!-- OPENING SCREEN -->
<section id="introScreen" class="screen active">
    <div class="hero">
        <div class="christmas-date">25 · 12 · CHRISTMAS DAY</div>
        <div class="snowflake">❄</div>

        <h1>The Little<br>Universe</h1>

        <p class="subtitle">
            Somewhere between a thousand stars and a million little moments,
            there's a surprise waiting with your name on it.
        </p>

        <div class="orbit"></div>

        <button class="main-button" onclick="startGame()">
            ENTER THE UNIVERSE &nbsp; ✦
        </button>

        <div class="tiny-note">A little challenge before your surprise.</div>
    </div>
</section>

<!-- GAME SCREEN -->
<section id="gameScreen" class="screen">
    <div class="game-heading">
        <div class="eyebrow">LEVEL 01 · THE CHRISTMAS QUEST</div>
        <h2>Gather the Starlight</h2>

        <p>
            Match three or more identical gems.<br>
            Collect 24 moon gems before your moves run out.
        </p>
    </div>

    <div class="game-panel">
        <div class="stats">
            <div class="stat">
                <small>MOON GEMS</small>
                <strong id="score">0</strong>
            </div>

            <div class="stat">
                <small>MOVES LEFT</small>
                <strong id="moves">22</strong>
            </div>

            <div class="stat">
                <small>GOAL</small>
                <strong>24</strong>
            </div>
        </div>

        <div class="goal-line">
            <span id="goalText">0 / 24 gems collected</span>
        </div>

        <div class="progress-track">
            <div id="progressFill" class="progress-fill"></div>
        </div>

        <div id="board"></div>

        <div id="gameMessage" class="game-message">
            Choose a gem, then choose an adjacent gem to swap.
        </div>

        <div class="game-help">
            Match 3 or more in a row. Bigger matches and chain reactions
            earn extra gems. You have 22 moves.
        </div>

        <div class="reset-row">
            <button class="small-button" onclick="resetGame()">
                RESTART LEVEL
            </button>
        </div>
    </div>
</section>

<!-- WIN SCREEN -->
<section id="winScreen" class="screen">
    <div class="win-screen">
        <div class="win-star">✧</div>
        <div class="eyebrow">LEVEL COMPLETED</div>

        <h2>You found the stars.</h2>

        <p>
            The universe has one last thing to show you.<br>
            This part is not a game. It's all yours.
        </p>

        <button class="main-button" onclick="openLetter()">
            OPEN YOUR CHRISTMAS SURPRISE ✦
        </button>

        <div class="tiny-note">25 December · Made with love</div>
    </div>
</section>

<!-- LETTER AND PHOTOS -->
<section id="revealScreen" class="screen">
    <div class="reveal-heading">
        <div class="eyebrow">A CHRISTMAS MEMORY</div>
        <h2>For my favourite person.</h2>
        <p>Some moments deserve their own little universe.</p>
    </div>

    <div class="memory-stage">

        <!-- POETIC LETTER -->
        <div class="letter">
            <div class="letter-top">A LITTLE NOTE · 25 DECEMBER</div>

            <h3>My Veduuu,</h3>

            <p>
                If I could gather every little star in the sky,
                I'd leave them at your doorstep tonight.
                Not because the universe needs more light,
                but because you deserve a little more magic.
            </p>

            <p>
                Somewhere between our silly conversations,
                our endless teasing, and the quiet moments,
                you became a part of my favourite memories.
                And somehow, even ordinary days feel different
                when they have a little bit of you in them.
            </p>

            <p>
                I wish I could fold the distance into a paper star,
                keep it inside my pocket, and find my way to you.
                Until then, I'll keep collecting little moments,
                saving every laugh, and choosing us through
                all the miles in between.
            </p>

            <p>
                And if love were a universe,
                I'd still find you in every constellation.
                Not because every day is perfect,
                but because even on the ordinary ones,
                I'm glad our paths crossed.
            </p>

            <p>
                So here's my tiny Christmas universe,
                filled with pieces of us.
                May we have a thousand more memories
                to look back on, laugh about, and treasure.
            </p>

            <div class="signoff">Always yours,</div>

            <div class="date-inside">
                25 · DECEMBER · CHRISTMAS
            </div>
        </div>

        <!-- CIRCULAR PHOTO ORBIT -->
        <div id="photoOrbit" class="photo-orbit"></div>

    </div>

    <div class="music-note">
        ♫ &nbsp; A song for this little universe is playing.
    </div>

    <div style="text-align:center; margin:25px 0 50px;">
        <button class="small-button" onclick="startMusic(true)">
            ▶ PLAY OUR SONG AGAIN
        </button>
    </div>
</section>

<div class="footer">
    MADE OF LITTLE MOMENTS &nbsp; ✦ &nbsp; 25 DECEMBER
</div>

</div>
</div>

<div id="musicPlayer"></div>

<script>
const PHOTOS = __PHOTOS__;
const YOUTUBE_ID = "__YOUTUBE_ID__";

const symbols = ["💎", "🌙", "⭐", "🪐", "🔮"];
const SIZE = 7;
const GOAL = 24;
const START_MOVES = 22;

let board = [];
let selected = null;
let moves = START_MOVES;
let score = 0;
let matchedTotal = 0;
let locked = false;
let won = false;
let audioContext = null;
let musicStarted = false;


function showScreen(id) {
    document.querySelectorAll(".screen").forEach(s => {
        s.classList.remove("active");
    });

    document.getElementById(id).classList.add("active");
    window.scrollTo({top: 0, behavior: "smooth"});
}


function createStars() {
    const field = document.getElementById("starfield");

    for (let i = 0; i < 125; i++) {
        const star = document.createElement("div");
        star.className = "star";
        star.style.left = Math.random() * 100 + "%";
        star.style.top = Math.random() * 100 + "%";
        star.style.animationDelay = (Math.random() * 4) + "s";
        star.style.animationDuration = (2 + Math.random() * 4) + "s";
        field.appendChild(star);
    }
}


function sound(type) {
    try {
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (!AudioCtx) return;

        if (!audioContext) audioContext = new AudioCtx();
        if (audioContext.state === "suspended") audioContext.resume();

        const now = audioContext.currentTime;
        const osc = audioContext.createOscillator();
        const gain = audioContext.createGain();

        osc.connect(gain);
        gain.connect(audioContext.destination);

        let start = 440;
        let end = 660;
        let duration = 0.12;
        let wave = "sine";
        let volume = 0.08;

        if (type === "select") {
            start = 520;
            end = 720;
            duration = 0.08;
        } else if (type === "swap") {
            start = 300;
            end = 560;
            duration = 0.12;
        } else if (type === "invalid") {
            start = 180;
            end = 110;
            duration = 0.16;
            wave = "triangle";
        } else if (type === "match") {
            start = 550;
            end = 950;
            duration = 0.2;
            volume = 0.11;
        } else if (type === "win") {
            start = 660;
            end = 1320;
            duration = 0.5;
            volume = 0.12;
        }

        osc.type = wave;
        osc.frequency.setValueAtTime(start, now);
        osc.frequency.exponentialRampToValueAtTime(end, now + duration);

        gain.gain.setValueAtTime(volume, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + duration);

        osc.start(now);
        osc.stop(now + duration);

    } catch (e) {
        // Sound effects are optional.
    }
}


function startGame() {
    sound("select");
    showScreen("gameScreen");
    resetGame();
}


function randomGem() {
    return Math.floor(Math.random() * symbols.length);
}


function makeBoard() {
    let attempts = 0;

    while (attempts < 200) {
        attempts++;
        const newBoard = [];

        for (let r = 0; r < SIZE; r++) {
            newBoard[r] = [];

            for (let c = 0; c < SIZE; c++) {
                let gem;
                let tries = 0;

                do {
                    gem = randomGem();
                    tries++;
                } while (
                    tries < 30 &&
                    (
                        (c >= 2 &&
                         newBoard[r][c-1] === gem &&
                         newBoard[r][c-2] === gem) ||
                        (r >= 2 &&
                         newBoard[r-1][c] === gem &&
                         newBoard[r-2][c] === gem)
                    )
                );

                newBoard[r][c] = gem;
            }
        }

        board = newBoard;

        if (hasPossibleMove()) return;
    }
}


function findMatches() {
    const found = new Set();

    // Horizontal matches
    for (let r = 0; r < SIZE; r++) {
        let start = 0;

        while (start < SIZE) {
            let end = start + 1;

            while (
                end < SIZE &&
                board[r][end] === board[r][start]
            ) {
                end++;
            }

            if (board[r][start] !== null && end - start >= 3) {
                for (let c = start; c < end; c++) {
                    found.add(r + "," + c);
                }
            }

            start = end;
        }
    }

    // Vertical matches
    for (let c = 0; c < SIZE; c++) {
        let start = 0;

        while (start < SIZE) {
            let end = start + 1;

            while (
                end < SIZE &&
                board[end][c] === board[start][c]
            ) {
                end++;
            }

            if (board[start][c] !== null && end - start >= 3) {
                for (let r = start; r < end; r++) {
                    found.add(r + "," + c);
                }
            }

            start = end;
        }
    }

    return [...found].map(key => key.split(",").map(Number));
}


function hasPossibleMove() {
    for (let r = 0; r < SIZE; r++) {
        for (let c = 0; c < SIZE; c++) {
            const neighbors = [
                [r, c + 1],
                [r + 1, c]
            ];

            for (const [nr, nc] of neighbors) {
                if (nr >= SIZE || nc >= SIZE) continue;

                [board[r][c], board[nr][nc]] =
                    [board[nr][nc], board[r][c]];

                const possible = findMatches().length > 0;

                [board[r][c], board[nr][nc]] =
                    [board[nr][nc], board[r][c]];

                if (possible) return true;
            }
        }
    }

    return false;
}


function renderBoard() {
    const container = document.getElementById("board");
    container.innerHTML = "";

    for (let r = 0; r < SIZE; r++) {
        for (let c = 0; c < SIZE; c++) {
            const tile = document.createElement("button");
            tile.className = "tile";
            tile.type = "button";
            tile.dataset.r = r;
            tile.dataset.c = c;
            tile.textContent = symbols[board[r][c]] || "";

            if (selected && selected[0] === r && selected[1] === c) {
                tile.classList.add("selected");
            }

            tile.addEventListener("click", () => chooseTile(r, c));
            container.appendChild(tile);
        }
    }
}


function chooseTile(r, c) {
    if (locked || won) return;

    if (!selected) {
        selected = [r, c];
        sound("select");
        renderBoard();
        return;
    }

    const [sr, sc] = selected;

    if (sr === r && sc === c) {
        selected = null;
        renderBoard();
        return;
    }

    const adjacent =
        (Math.abs(sr-r) === 1 && sc === c) ||
        (Math.abs(sc-c) === 1 && sr === r);

    if (!adjacent) {
        selected = [r, c];
        sound("select");
        renderBoard();
        return;
    }

    selected = null;
    attemptSwap(sr, sc, r, c);
}


function wait(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}


function swapCells(r1, c1, r2, c2) {
    [board[r1][c1], board[r2][c2]] =
        [board[r2][c2], board[r1][c1]];
}


async function attemptSwap(r1, c1, r2, c2) {
    locked = true;

    swapCells(r1, c1, r2, c2);
    renderBoard();
    sound("swap");

    await wait(180);

    let matches = findMatches();

    if (matches.length === 0) {
        swapCells(r1, c1, r2, c2);
        renderBoard();
        sound("invalid");

        document.getElementById("gameMessage").textContent =
            "That move didn't make a match. Try another pair!";

        locked = false;
        return;
    }

    moves--;
    updateStats();

    await clearMatches();

    if (matchedTotal >= GOAL) {
        finishGame();
        return;
    }

    if (moves <= 0) {
        document.getElementById("gameMessage").textContent =
            "Almost! Try the level again — you can do it.";

        locked = false;
        return;
    }

    if (!hasPossibleMove()) {
        document.getElementById("gameMessage").textContent =
            "The stars have rearranged themselves!";

        makeBoard();
        renderBoard();

    } else {
        document.getElementById("gameMessage").textContent =
            "Lovely match! Keep collecting the moon gems.";
    }

    locked = false;
}


async function clearMatches() {
    let chain = 0;

    while (true) {
        const matches = findMatches();
        if (matches.length === 0) break;

        chain++;
        matchedTotal += matches.length;
        score += matches.length * 100 * Math.min(chain, 3);

        sound("match");

        const matchedSet = new Set(
            matches.map(([r,c]) => r + "," + c)
        );

        const tiles = document.querySelectorAll(".tile");

        tiles.forEach(tile => {
            const key = tile.dataset.r + "," + tile.dataset.c;

            if (matchedSet.has(key)) {
                tile.classList.add("clearing");
            }
        });

        updateStats();
        await wait(260);

        matches.forEach(([r,c]) => {
            board[r][c] = null;
        });

        // Gravity: let the gems fall down.
        for (let c = 0; c < SIZE; c++) {
            const remaining = [];

            for (let r = SIZE - 1; r >= 0; r--) {
                if (board[r][c] !== null) {
                    remaining.push(board[r][c]);
                }
            }

            for (let r = SIZE - 1; r >= 0; r--) {
                board[r][c] =
                    remaining[SIZE - 1 - r] !== undefined
                    ? remaining[SIZE - 1 - r]
                    : randomGem();
            }
        }

        renderBoard();
        await wait(200);
    }

    updateStats();
}


function updateStats() {
    document.getElementById("score").textContent = matchedTotal;
    document.getElementById("moves").textContent = moves;

    document.getElementById("goalText").textContent =
        Math.min(matchedTotal, GOAL) + " / " + GOAL + " gems collected";

    document.getElementById("progressFill").style.width =
        Math.min(100, matchedTotal / GOAL * 100) + "%";
}


function resetGame() {
    selected = null;
    moves = START_MOVES;
    score = 0;
    matchedTotal = 0;
    locked = false;
    won = false;

    makeBoard();
    renderBoard();
    updateStats();

    document.getElementById("gameMessage").textContent =
        "Choose a gem, then choose an adjacent gem to swap.";
}


function finishGame() {
    won = true;
    locked = true;
    sound("win");

    confettiBurst();
    startMusic(false);

    setTimeout(() => {
        showScreen("winScreen");
    }, 700);
}


function confettiBurst() {
    const colors = ["#e9c985", "#c5a8ff", "#f4c4dd", "#ffffff"];

    for (let i = 0; i < 85; i++) {
        const piece = document.createElement("div");
        piece.className = "confetti";
        piece.style.left = Math.random() * 100 + "%";
        piece.style.background =
            colors[Math.floor(Math.random() * colors.length)];
        piece.style.animationDelay = Math.random() * 1.5 + "s";
        piece.style.animationDuration = (2.5 + Math.random() * 2) + "s";

        document.body.appendChild(piece);

        setTimeout(() => piece.remove(), 5500);
    }
}


function startMusic(forceNew) {
    const player = document.getElementById("musicPlayer");

    if (musicStarted && !forceNew) return;

    musicStarted = true;
    player.innerHTML = "";

    const iframe = document.createElement("iframe");
    iframe.width = "1";
    iframe.height = "1";
    iframe.allow = "autoplay; encrypted-media; picture-in-picture";
    iframe.referrerPolicy = "strict-origin-when-cross-origin";

    iframe.src =
        "https://www.youtube.com/embed/" +
        YOUTUBE_ID +
        "?autoplay=1&playsinline=1&controls=1&rel=0";

    player.appendChild(iframe);
}


function openLetter() {
    showScreen("revealScreen");
    buildPhotos();
    confettiBurst();
    startMusic(false);
}


/* =========================================================
   CIRCULAR PHOTO ORBIT

   12 photos are placed evenly around an ellipse.
   The letter remains in the centre.
   ========================================================= */

function buildPhotos() {
    const orbit = document.getElementById("photoOrbit");

    if (orbit.dataset.built === "yes") return;

    orbit.dataset.built = "yes";

    const total = PHOTOS.length;

    const rotations = [
        -5, 3, -3, 4, -2, 5,
        -4, 2, -5, 3, -2, 4
    ];

    PHOTOS.forEach((photo, index) => {
        const card = document.createElement("div");
        card.className = "memory-photo";

        /*
          Elliptical circular orbit:
          X radius = 49% of stage width
          Y radius = 43% of stage height

          This keeps the photos around the outside
          instead of placing them over the letter.
        */

        const angle =
            (Math.PI * 2 * index / total) - Math.PI / 2;

        const x = 50 + Math.cos(angle) * 49;
        const y = 50 + Math.sin(angle) * 43;

        card.style.left = x + "%";
        card.style.top = y + "%";

        const rotation = rotations[index % rotations.length];

        card.style.transform =
            "translate(-50%,-50%) rotate(" + rotation + "deg)";

        card.style.setProperty(
            "--delay",
            (0.15 + index * 0.12) + "s"
        );

        card.style.setProperty(
            "--rotation",
            rotation + "deg"
        );

        const image = document.createElement("img");

        if (photo.src) {
            image.src = photo.src;
            image.alt = "Memory " + (index + 1);
            image.loading = "eager";
        } else {
            image.style.display = "none";
        }

        const number = document.createElement("div");
        number.className = "photo-number";
        number.textContent =
            "MEMORY " + String(index + 1).padStart(2, "0");

        card.appendChild(image);

        if (!photo.src) {
            const fallback = document.createElement("div");
            fallback.className = "no-photo";
            fallback.textContent = "✦";
            card.appendChild(fallback);
        }

        card.appendChild(number);
        orbit.appendChild(card);
    });
}


createStars();
</script>

</body>
</html>
"""

page = page.replace("__PHOTOS__", PHOTO_JSON)
page = page.replace("__YOUTUBE_ID__", YOUTUBE_ID)

# Render the full interactive experience
components.html(
    page,
    height=5200,
    scrolling=True
)

# ============================================================
# PHOTO DIAGNOSTICS
# ============================================================

with st.expander("Photo detection check"):
    st.write("App folder:", str(BASE))

    found_count = sum(1 for p in PHOTOS if p["src"])

    st.write(f"Photos found: {found_count} / {PHOTO_COUNT}")

    for photo in PHOTOS:
        if photo["src"]:
            st.success(f"Found: {photo['name']}")
        else:
            st.warning(f"Missing: {photo['name']}")

    st.caption(
        "Keep photo01.jpg.jpeg through photo12.jpg.jpeg "
        "in the same folder as app.py. "
        "The app also searches subfolders."
    )

st.caption(
    "If the song does not autoplay, tap the Play Our Song Again button. "
    "YouTube and browser autoplay restrictions can sometimes require a tap."
)