from flask import Flask, render_template_string

app = Flask(__name__)

NOME_DELA = "Mel"

HTML = f"""
<!DOCTYPE html>
<html lang="pt-br">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Desculpa</title>

<style>
* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    font-family: Arial, sans-serif;
    height: 100vh;
    overflow: hidden;
}}

.background {{
    position: fixed;
    inset: 0;
    background: url('/static/fundo.jpg') center/cover no-repeat;
    filter: blur(10px);
    transform: scale(1.1);
}}

.overlay {{
    position: relative;
    z-index: 2;
    height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 20px;
}}

.card {{
    background: rgba(2, 6, 23, 0.85);
    color: #e5e7eb;
    padding: 25px;
    max-width: 420px;
    width: 100%;
    border-radius: 18px;
    text-align: center;
    animation: fadeIn 1.5s ease;
}}

h1 {{
    color: #f87171;
    font-size: 1.8rem;
}}

p {{
    margin-top: 15px;
    line-height: 1.6;
    font-size: 1rem;
    animation: slideUp 1.2s ease;
}}

button {{
    margin-top: 20px;
    width: 60px;
    height: 60px;
    border-radius: 50%;
    border: none;
    background: #f87171;
    font-size: 26px;
    cursor: pointer;
    box-shadow: 0 0 15px rgba(248,113,113,0.6);
}}

@keyframes fadeIn {{
    from {{ opacity: 0; }}
    to {{ opacity: 1; }}
}}

@keyframes slideUp {{
    from {{ transform: translateY(20px); opacity: 0; }}
    to {{ transform: translateY(0); opacity: 1; }}
}}
</style>
</head>

<body>

<div class="background"></div>

<div class="overlay">
    <div class="card">
        <h1>Desculpa, {NOME_DELA}</h1>

        <p>
            Eu sei que errei e me arrependo de verdade.
            Nunca quis te machucar.
        </p>

        <p>
            Eu prometo que vou mudar e ser melhor,
            porque ainda gosto muito de você, e eu não ligo se a minha familia nao aprova.
        </p>

        <button id="playBtn" onclick="toggleMusic()">▶️</button>
    </div>
</div>

<audio id="music" loop>
    <source src="/static/musica.mp3" type="audio/mpeg">
</audio>

<script>
let music = document.getElementById("music");
let btn = document.getElementById("playBtn");
let playing = false;

function toggleMusic() {{
    if (!playing) {{
        music.play();
        btn.innerHTML = "⏸️";
        playing = true;
    }} else {{
        music.pause();
        btn.innerHTML = "▶️";
        playing = false;
    }}
}}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
