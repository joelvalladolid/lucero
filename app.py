"""
Sorpresa de cumpleaños — Ponmi 🎂☄️
app.py — archivo principal.

═══════════════════════════════════════════════════════
  PARA EDITAR CONTENIDO sin tocar la lógica:
  → Preguntas del quiz:  sección  QUIZ  (abajo, ≈línea 40)
  → Timeline/reveal:     content/timeline.py
═══════════════════════════════════════════════════════
"""

import sys
import base64
import streamlit as st
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from content.timeline import TIMELINE


# ╔══════════════════════════════════════════════════════════════════════════════╗
# ║              ★  ZONA DE EDICIÓN FÁCIL  ★                                   ║
# ║  Solo toca este bloque si quieres cambiar textos, preguntas o contraseña.   ║
# ╚══════════════════════════════════════════════════════════════════════════════╝

# ── Contraseña easter egg (ella no la sabe, no necesita saberla) ──────────────
PASSWORD_REAL = "infinito"

# ── Apodos que aparecen en el reveal ──────────────────────────────────────────
NOMBRE_CUMPLEAÑERA = "mi niñita"
APODOS_BANNER      = "preciosa · buena · tierna · curiosa · graciosa · bien loquita <span style='color:#f4c95d;'>✦</span>"

# ══════════════════════════════════════════════════════════════════════════════
#  PREGUNTAS DEL QUIZ
#  ─────────────────────────────────────────────────────────────────────────────
#  Cada pregunta es un dict con:
#    "pregunta"             → el texto de la pregunta
#    "opciones"             → lista de 3 strings [A, B, C]
#    "correcta"             → índice 0/1/2 de la opción "suya"
#    "comentario_correcta"  → texto si elige la correcta
#    "comentario_incorrecta"→ texto si elige otra
#  ─────────────────────────────────────────────────────────────────────────────
QUIZ = [
    # ── Pregunta 1 ──────────────────────────────────────────────────────────
    {
        "pregunta": "¿Qué va a pasar el día que algo logre separarnos?",
        "opciones": [
            "Inflación cósmica acelerada y colapso gradual de la materia bariónica",
            "Nada, las leyes de la termodinámica son bastante estables",
            "Que llegue un bing bang, y ahí sí, recién ahí, me desocupo",
        ],
        "correcta": 2,
        "comentario_correcta":   "Exacto uwu — y eso nunca va a pasar ☄️",
        "comentario_incorrecta": "Si tú dices que esa es, esa es uwu",
    },
    # ── Pregunta 2 ──────────────────────────────────────────────────────────
    {
        "pregunta": "28 de diciembre del 2023, el primer día que hablamos. ¿Cuál fue mi «diagnóstico» sobre mi propia personalidad?",
        "opciones": [
            "Introvertido con tendencias sociales moderadas",
            "Una persona emocionalmente estable y de trato fácil",
            "Tóxico. Porque se nota. Y siendo tóxico todo es más divertido",
        ],
        "correcta": 2,
        "comentario_correcta":   "Esa es la respuesta correcta(?) 🏴",
        "comentario_incorrecta": "Mmm, casi — pero te creo igual v:",
    },
    # ── Pregunta 3 ──────────────────────────────────────────────────────────
    {
        "pregunta": "Según la profe de religión del colegio, ¿la palabra «fe» lleva tilde?",
        "opciones": [
            "Sí, siempre",
            "Depende del contexto gramatical",
            'Nunca lleva — pero "fé" con tilde suena más ferviente, y esa fue tu respuesta',
        ],
        "correcta": 2,
        "comentario_correcta":   "Tú y tu fé con tilde uwu ✨",
        "comentario_incorrecta": "Válido también v: — la fe es la fe, con o sin tilde",
    },
    # ── Pregunta 4 ──────────────────────────────────────────────────────────
    {
        "pregunta": "¿Qué hace Yanguito cuando hay pesadillas?",
        "opciones": [
            "Nada, es un objeto inanimado sin función biológica",
            "Funciona como amortiguador térmico para el colchón",
            'Las espanta — literal: "yanguito sí me quita las pesadillas"',
        ],
        "correcta": 2,
        "comentario_correcta":   "¡Yanguito al rescate! 🐺💛",
        "comentario_incorrecta": "Mmm, te creo igual uwu — aunque Yanguito sí las espanta",
    },
    # ── Pregunta 5 ──────────────────────────────────────────────────────────
    {
        "pregunta": "¿Cuál dijiste que ha sido tu animal favorito por años?",
        "opciones": [
            "El delfín, por su inteligencia social",
            "El águila, por su simbolismo de libertad",
            'El lobo — por eso ahora hay un "lobo hermoso" oficial en tu vida',
        ],
        "correcta": 2,
        "comentario_correcta":   "Ahí está 🐺 — el lobo hermoso te lo confirma",
        "comentario_incorrecta": "Te creo igual uwu — de todas formas el lobo hermoso también es tuyo",
    },
    # ── Pregunta 6 ──────────────────────────────────────────────────────────
    {
        "pregunta": "¿Qué cantamos cuando NO es tu cumpleaños?",
        "opciones": [
            "Las mañanitas, versión adaptada",
            "Cumpleaños feliz, en formato irónico",
            '"Feliz feliz no cumpleaños" 🎁 — nuestra versión de Alicia en el País de las Maravillas',
        ],
        "correcta": 2,
        "comentario_correcta":   "365 días al año menos uno uwu 🎁",
        "comentario_incorrecta": "Mmm, casi — es la de Alicia, uwu",
    },
    # ── Pregunta 7 ──────────────────────────────────────────────────────────
    {
        "pregunta": "El regalo nuevo viene de una serie que...",
        "opciones": [
            "Ya vimos completa los dos",
            "Es un documental sobre payasos reales",
            "Es The Amazing Digital Circus, y Ponmi ya es oficialmente parte de la familia",
        ],
        "correcta": 2,
        "comentario_correcta":   "¡Ponmi llegó para quedarse! 🤡✨",
        "comentario_incorrecta": "Si tú dices que esa es, esa es uwu — igual Ponmi ya es tuya",
    },
    # ── Pregunta 8 ──────────────────────────────────────────────────────────
    {
        "pregunta": 'De todos los apodos de "mi niñita ___", ¿cuál resume mejor cómo te veo?',
        "opciones": [
            "Solo uno de ellos es el verdadero, el resto son de relleno",
            "Ninguno, son cariño sin sentido real detrás",
            "Todos a la vez: preciosa, buena, tierna, curiosa, graciosa, bien loquita — el combo completo",
        ],
        "correcta": 2,
        "comentario_correcta":   "El combo completo, siempre uwu ❤️",
        "comentario_incorrecta": "No, son todos — todos a la vez, en serio uwu",
    },
]

# Comentarios alternativos rotantes para respuestas incorrectas
COMENTARIOS_INCORRECTOS_ALT = [
    "Si tú dices que esa es, esa es uwu",
    "Mmm, casi uwu",
    "Te creo igual uwu",
    "Válido también v:",
    "Esa también podría ser uwu",
]

# ╔══════════════════════════════════════════════════════════════════════════════╗
# ║              FIN DE ZONA DE EDICIÓN FÁCIL                                   ║
# ╚══════════════════════════════════════════════════════════════════════════════╝


# ─────────────────────────────────────────────────────────────────────────────
#  UTILIDADES
# ─────────────────────────────────────────────────────────────────────────────

def img_to_b64(path: str) -> str | None:
    p = Path(path)
    if p.exists():
        with open(p, "rb") as f:
            ext = p.suffix.lower().strip(".")
            mime = "jpeg" if ext in ("jpg", "jpeg") else ext
            return f"data:image/{mime};base64,{base64.b64encode(f.read()).decode()}"
    return None


def ss(key, default=None):
    if key not in st.session_state:
        st.session_state[key] = default
    return st.session_state[key]


# ─────────────────────────────────────────────────────────────────────────────
#  CSS GLOBAL (lock + quiz)
# ─────────────────────────────────────────────────────────────────────────────

def inject_global_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@300;400;500;600;700&family=Nunito:wght@300;400;600;700&family=Baloo+2:wght@400;500;700&display=swap');

    html, body, [data-testid="stAppViewContainer"], .stApp,
    [data-testid="stMain"] { background: transparent !important; }
    [data-testid="stAppViewContainer"] { background: #0f0a1a !important; }
    [data-testid="stHeader"]    { display: none !important; }
    [data-testid="stToolbar"]   { display: none !important; }
    [data-testid="stDecoration"]{ display: none !important; }
    section[data-testid="stSidebar"] { display: none !important; }

    ::-webkit-scrollbar { width: 4px; }
    ::-webkit-scrollbar-track { background: #0f0a1a; }
    ::-webkit-scrollbar-thumb { background: #4a4e8f; border-radius: 4px; }

    .block-container {
        padding-top: 0.5rem !important;
        padding-bottom: 2rem !important;
        max-width: 700px !important;
    }

    .stButton > button {
        font-family: 'Fredoka', sans-serif !important;
        font-weight: 500 !important;
        letter-spacing: 0.5px;
        border-radius: 14px !important;
        transition: all 0.22s ease !important;
        cursor: pointer !important;
        border: none !important;
    }

    .stRadio > div { gap: 6px !important; }
    .stRadio label {
        font-family: 'Nunito', sans-serif !important;
        color: #e0d8f0 !important;
        font-size: 0.95rem !important;
    }

    /* Password input — puntitos visibles sobre fondo oscuro */
    .stTextInput > div > div > input[type="password"],
    .stTextInput > div > div > input {
        font-family: 'Nunito', sans-serif !important;
        background: rgba(15, 10, 26, 0.85) !important;
        border: 1.5px solid #4a4e8f !important;
        border-radius: 14px !important;
        color: #e8e0ff !important;
        caret-color: #ff8fb1 !important;
        text-align: center !important;
        font-size: 1.1rem !important;
        padding: 10px 16px !important;
        box-shadow: inset 0 0 0 1000px rgba(15,10,26,0.92) !important;
        -webkit-text-fill-color: #e8e0ff !important;
    }
    .stTextInput > div > div > input::placeholder {
        color: #4a4060 !important;
        -webkit-text-fill-color: #4a4060 !important;
        letter-spacing: 1px;
    }
    .stTextInput > div > div > input:focus {
        border-color: #ff8fb1 !important;
        box-shadow: 0 0 0 2px rgba(255,143,177,0.2),
                    inset 0 0 0 1000px rgba(15,10,26,0.92) !important;
        outline: none !important;
    }
    .stTextInput label { display: none !important; }

    .stProgress > div > div {
        background: linear-gradient(90deg, #7fd8e8, #ff8fb1) !important;
        border-radius: 99px !important;
    }
    .stProgress { border-radius: 99px !important; overflow: hidden; }

    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(10px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    @keyframes floatY {
        0%, 100% { transform: translateY(0px); }
        50%       { transform: translateY(-10px); }
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50%       { opacity: 0.35; }
    }
    </style>
    """, unsafe_allow_html=True)


def inject_button_styles(mode: str = "dark"):
    if mode == "warm":
        g1, g2 = "#ff8fb1", "#c47ab5"
        h1, h2 = "#ff6fa0", "#a455a0"
        shadow  = "rgba(255,143,177,0.4)"
    else:
        g1, g2 = "#5a60c0", "#2d2545"
        h1, h2 = "#6a70d8", "#3d3565"
        shadow  = "rgba(90,96,192,0.4)"

    st.markdown(f"""
    <style>
    .stButton > button {{
        background: linear-gradient(135deg, {g1}, {g2}) !important;
        color: #f3eef9 !important;
        padding: 10px 22px !important;
        font-size: 1rem !important;
    }}
    .stButton > button:hover {{
        background: linear-gradient(135deg, {h1}, {h2}) !important;
        box-shadow: 0 6px 22px {shadow} !important;
        transform: translateY(-2px) !important;
    }}
    .stButton > button:active {{ transform: translateY(0px) !important; }}
    </style>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
#  CANVAS DE ESTRELLAS (lock / quiz)
# ─────────────────────────────────────────────────────────────────────────────

STAR_CANVAS_JS = """
<style>
#sc{{position:fixed;top:0;left:0;width:100vw;height:100vh;z-index:-1;pointer-events:none;}}
</style>
<canvas id="sc"></canvas>
<script>
(function(){{
  var c=document.getElementById('sc'),ctx=c.getContext('2d');
  var W=window.innerWidth,H=window.innerHeight;
  c.width=W;c.height=H;
  window.addEventListener('resize',function(){{W=window.innerWidth;H=window.innerHeight;c.width=W;c.height=H;init();}});
  var N=130,stars=[],comets=[];
  function rnd(a,b){{return Math.random()*(b-a)+a;}}
  function init(){{
    stars=[];
    for(var i=0;i<N;i++)stars.push({{x:rnd(0,W),y:rnd(0,H),r:rnd(0.3,2.1),
      a:rnd(0,1),da:rnd(0.003,0.011)*(Math.random()>.5?1:-1),
      vx:rnd(-0.1,0.1),vy:rnd(-0.06,0.08),
      col:Math.random()>.5?'rgba({ca},':'rgba({cb},'}});
  }}
  function frame(){{
    ctx.clearRect(0,0,W,H);
    stars.forEach(function(s){{
      s.a+=s.da;if(s.a<=0||s.a>=1)s.da*=-1;
      s.x+=s.vx;s.y+=s.vy;
      if(s.x<0)s.x=W;if(s.x>W)s.x=0;
      if(s.y<0)s.y=H;if(s.y>H)s.y=0;
      ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,Math.PI*2);
      ctx.fillStyle=s.col+Math.min(s.a,0.8)+')';ctx.fill();
    }});
    if(comets.length<3&&Math.random()<0.012)comets.push({{
      x:rnd(0,W*.7),y:rnd(0,H*.3),vx:rnd(3,7),vy:rnd(1.5,3.5),len:rnd(55,130),a:0.9
    }});
    for(var i=comets.length-1;i>=0;i--){{
      var cm=comets[i];
      var g=ctx.createLinearGradient(cm.x,cm.y,cm.x-cm.len,cm.y-cm.len*.4);
      g.addColorStop(0,'rgba(255,255,255,'+cm.a+')');
      g.addColorStop(1,'rgba(127,216,232,0)');
      ctx.beginPath();ctx.moveTo(cm.x,cm.y);ctx.lineTo(cm.x-cm.len,cm.y-cm.len*.4);
      ctx.strokeStyle=g;ctx.lineWidth=1.5;ctx.stroke();
      cm.x+=cm.vx;cm.y+=cm.vy;cm.a-=0.011;
      if(cm.a<=0||cm.x>W+60||cm.y>H+60)comets.splice(i,1);
    }}
    requestAnimationFrame(frame);
  }}
  init();frame();
}})();
</script>
"""

def render_starfield(mode="dark"):
    if mode == "warm":
        ca, cb = "255,143,177", "127,216,232"
    else:
        ca, cb = "127,216,232", "164,144,194"
    st.markdown(STAR_CANVAS_JS.format(ca=ca, cb=cb), unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
#  ESTADO: LOCK
# ─────────────────────────────────────────────────────────────────────────────

def render_lock():
    render_starfield("dark")

    st.markdown("""
    <div style="display:flex;flex-direction:column;align-items:center;
                padding-top:clamp(50px,13vh,110px);padding-bottom:30px;">
        <div style="font-size:clamp(3rem,9vw,5rem);
                    filter:drop-shadow(0 0 20px rgba(127,216,232,0.55));
                    animation:floatY 4s ease-in-out infinite;">☄️</div>
        <div style="font-family:'Fredoka',sans-serif;font-size:clamp(0.9rem,3vw,1.1rem);
                    color:#6a5e88;letter-spacing:2.5px;text-transform:uppercase;margin-top:10px;">
            Zona restringida</div>
        <div style="font-family:'Baloo 2',sans-serif;
                    font-size:clamp(2rem,7.5vw,3.4rem);font-weight:700;
                    color:#f3eef9;text-align:center;line-height:1.15;margin-top:8px;">
            Para <span style="color:#ff8fb1;">mi niñita</span> ❤️</div>
        <div style="font-family:'Nunito',sans-serif;color:#4a3f65;
                    font-size:0.88rem;margin-top:6px;margin-bottom:clamp(28px,7vh,60px);">
            solo ella sabe entrar ✨</div>
    </div>
    """, unsafe_allow_html=True)

    col_l, col_m, col_r = st.columns([1, 2, 1])
    with col_m:
        st.markdown("""<style>[data-testid="stForm"] { border: none; padding: 0; background: transparent; }</style>""", unsafe_allow_html=True)
        with st.form("pwd_form", clear_on_submit=False):
            pwd = st.text_input("pwd", type="password", placeholder="✦  contraseña  ✦",
                                key="pwd_input", label_visibility="hidden")
            btn_entrar = st.form_submit_button("✦ Entrar ✦", use_container_width=True)

    if ss("lock_wrong_msg", False):
        st.markdown("""
        <div style="text-align:center;font-family:'Nunito',sans-serif;
                    color:#a490c2;font-size:1rem;margin-top:8px;animation:fadeUp 0.35s ease;">
            Mmm, esa no es ☄️&nbsp; Pero tranquila, hay otra forma de entrar...
        </div>""", unsafe_allow_html=True)
        col_l2, col_m2, col_r2 = st.columns([1, 2, 1])
        with col_m2:
            if st.button("❤️ ¿Olvidaste tu contraseña? →", key="btn_quiz", use_container_width=True):
                st.session_state.update({
                    "estado": "quiz", "quiz_idx": 0, "quiz_aciertos": 0,
                    "quiz_respondida": False, "quiz_comentario": "",
                    "quiz_es_correcta": False,
                })
                st.rerun()

    if btn_entrar:
        if pwd.lower().strip() == PASSWORD_REAL:
            st.session_state["estado"] = "reveal"
        else:
            st.session_state["lock_wrong_msg"] = True
        st.rerun()


# ─────────────────────────────────────────────────────────────────────────────
#  ESTADO: QUIZ
# ─────────────────────────────────────────────────────────────────────────────

def render_quiz():
    render_starfield("dark")

    idx   = ss("quiz_idx", 0)
    total = len(QUIZ)

    st.markdown("""
    <div style="text-align:center;padding-top:clamp(18px,4vh,44px);padding-bottom:14px;">
        <div style="font-family:'Fredoka',sans-serif;font-size:0.9rem;color:#7fd8e8;
                    letter-spacing:1.8px;text-transform:uppercase;margin-bottom:4px;">
            Camino alternativo ☄️</div>
        <div style="font-family:'Baloo 2',sans-serif;font-size:clamp(1.5rem,5.5vw,2.2rem);
                    font-weight:700;color:#f3eef9;line-height:1.2;">
            Cuánto nos conocemos</div>
    </div>""", unsafe_allow_html=True)

    estrellas = "".join([
        f'<span style="color:#ff8fb1;font-size:1.15rem;">★</span>&nbsp;' if i < idx else
        f'<span style="color:#7fd8e8;font-size:1.15rem;animation:pulse 1s infinite;">✦</span>&nbsp;' if i == idx else
        f'<span style="color:#1e1835;font-size:1.15rem;">☆</span>&nbsp;'
        for i in range(total)
    ])
    st.markdown(f"""
    <div style="text-align:center;letter-spacing:3px;margin-bottom:4px;">{estrellas}</div>
    <div style="font-family:'Nunito',sans-serif;text-align:center;color:#3a3060;
                font-size:0.8rem;margin-bottom:18px;">
        {min(idx+1,total)} / {total}</div>
    """, unsafe_allow_html=True)

    if idx >= total:
        aciertos = ss("quiz_aciertos", 0)
        st.markdown(f"""
        <div style="text-align:center;font-family:'Nunito',sans-serif;
                    color:#f3eef9;padding:28px 20px 10px;">
            <div style="font-size:3.2rem;margin-bottom:10px;">🎉</div>
            <div style="font-family:'Fredoka',sans-serif;font-size:1.6rem;
                        color:#ff8fb1;margin-bottom:8px;">¡Listo!</div>
            <div style="font-size:1rem;color:#a490c2;margin-bottom:20px;">
                Le acertaste a <b style="color:#7fd8e8;">{aciertos}</b> de {total} sobre nosotros uwu
            </div>
            <div style="font-size:0.86rem;color:#3d3460;">
                (El número no cuenta para nada — igual vas a ver la sorpresa ❤️)
            </div>
        </div>""", unsafe_allow_html=True)
        col_l, col_m, col_r = st.columns([1, 2, 1])
        with col_m:
            if st.button("✨ Ver la sorpresa →", key="btn_reveal", use_container_width=True):
                st.session_state["estado"] = "reveal"
                st.rerun()
        return

    q           = QUIZ[idx]
    respondida  = ss("quiz_respondida", False)
    es_correcta = ss("quiz_es_correcta", False)

    st.markdown(f"""
    <div style="background:rgba(255,255,255,0.04);border:1px solid rgba(74,78,143,0.3);
                border-radius:18px;padding:clamp(16px,4vw,26px);margin-bottom:14px;">
        <div style="font-family:'Nunito',sans-serif;font-size:0.75rem;color:#3d3060;
                    letter-spacing:1.8px;text-transform:uppercase;margin-bottom:7px;">
            Pregunta {idx + 1} de {total}</div>
        <div style="font-family:'Baloo 2',sans-serif;font-size:clamp(1rem,3.5vw,1.2rem);
                    font-weight:500;color:#f3eef9;line-height:1.5;">
            {q['pregunta']}</div>
    </div>""", unsafe_allow_html=True)

    if not respondida:
        for i, opcion in enumerate(q["opciones"]):
            letra = ["A", "B", "C"][i]
            if st.button(f"{letra})  {opcion}", key=f"op_{idx}_{i}", use_container_width=True):
                es_c = (i == q["correcta"])
                coment = (q["comentario_correcta"] if es_c else
                          (q["comentario_incorrecta"] if idx % 2 == 0
                           else COMENTARIOS_INCORRECTOS_ALT[idx % len(COMENTARIOS_INCORRECTOS_ALT)]))
                st.session_state.update({
                    "quiz_respondida":  True,
                    "quiz_comentario":  coment,
                    "quiz_es_correcta": es_c,
                    "quiz_aciertos":    ss("quiz_aciertos", 0) + (1 if es_c else 0),
                })
                st.rerun()
    else:
        for i, opcion in enumerate(q["opciones"]):
            letra      = ["A", "B", "C"][i]
            is_correct = (i == q["correcta"])
            bg     = "rgba(127,216,232,0.13)" if is_correct else "rgba(255,255,255,0.03)"
            border = "rgba(127,216,232,0.5)"  if is_correct else "rgba(74,78,143,0.18)"
            color  = "#7fd8e8"                if is_correct else "#5c4f7a"
            icon   = " ✦"                     if is_correct else ""
            st.markdown(f"""
            <div style="background:{bg};border:1px solid {border};border-radius:12px;
                        padding:11px 16px;margin-bottom:8px;font-family:'Nunito',sans-serif;
                        font-size:0.94rem;color:{color};">
                {letra})&nbsp; {opcion}{icon}
            </div>""", unsafe_allow_html=True)

        coment  = ss("quiz_comentario", "")
        c_color = "#7fd8e8" if es_correcta else "#a490c2"
        c_icon  = "✦"       if es_correcta else "☄️"
        st.markdown(f"""
        <div style="text-align:center;font-family:'Nunito',sans-serif;font-size:1rem;
                    color:{c_color};padding:13px;background:rgba(255,255,255,0.04);
                    border-radius:12px;margin:10px 0;animation:fadeUp 0.35s ease;">
            {c_icon}&nbsp; {coment}
        </div>""", unsafe_allow_html=True)

        col_l, col_m, col_r = st.columns([1, 2, 1])
        with col_m:
            sig = "→ Siguiente" if idx < total - 1 else "🎉 Ver resultado"
            if st.button(sig, key=f"btn_sig_{idx}", use_container_width=True):
                st.session_state.update({
                    "quiz_idx":         idx + 1,
                    "quiz_respondida":  False,
                    "quiz_comentario":  "",
                    "quiz_es_correcta": False,
                })
                st.rerun()


# ─────────────────────────────────────────────────────────────────────────────
#  ESTADO: REVEAL — overlay full-screen directo en el DOM
# ─────────────────────────────────────────────────────────────────────────────

def build_timeline_html() -> str:
    items = []
    for i, ev in enumerate(TIMELINE):
        is_last = (i == len(TIMELINE) - 1)
        
        img_html = ""
        if ev.get("imagen"):
            b64 = img_to_b64(ev["imagen"])
            if b64:
                img_html = f'''
                <div style="margin:16px auto;max-width:300px;">
                  <img src="{b64}" style="width:100%;aspect-ratio:1;object-fit:cover;
                    border-radius:12px;display:block;margin:0 auto;
                    box-shadow:0 8px 24px rgba(0,0,0,0.3);">
                </div>'''

        items.append(f'''
        <div class="bday-timeline-item" id="item-{i}">
          <div class="bday-timeline-dot {'dot-last' if is_last else ''}"></div>
          <div class="bday-timeline-card">
            <div class="bday-timeline-date">{ev['fecha']}</div>
            <div class="bday-timeline-title">{ev['titulo']}</div>
            {img_html}
            <div class="bday-timeline-text">{ev['texto']}</div>
          </div>
        </div>
        ''')
    return "".join(items)


def render_reveal():
    timeline_html = build_timeline_html()
    galaxy_b64 = img_to_b64("assets/galaxy_bg.png") or ""

    st.markdown('''
    <style>
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"], .stApp, body {
        background: #0d1b2a !important;
        overflow-x: hidden !important;
    }
    .block-container { padding: 0 !important; max-width: 100vw !important; }
    [data-testid="stHeader"],[data-testid="stToolbar"],
    [data-testid="stDecoration"],footer { display: none !important; }
    </style>
    ''', unsafe_allow_html=True)

    overlay = f'''
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600&family=Karla:wght@400;500&display=swap');

#bday-root {{
  position: absolute;
  top: 0; left: 0;
  width: 100vw;
  min-height: 100vh;
  z-index: 99999;
  background: url('{galaxy_b64}') center center / cover fixed, #0d1b2a;
  font-family: 'Karla', sans-serif;
  color: #f1ede4;
}}

/* ── Capa oscura encima de la galaxia para legibilidad ── */
#bday-bg-overlay {{
  position: fixed;
  inset: 0;
  background: rgba(5, 10, 18, 0.52);
  pointer-events: none;
  z-index: 0;
}}

/* ── Nebulosas: eliminadas, la foto ya provee la profundidad ── */

/* ── Canvas cometa ambiental ── */
#bday-ambient-canvas {{
  position: fixed;
  top: 0; left: 0;
  width: 100vw; height: 100vh;
  pointer-events: none;
  z-index: 1;
}}

/* ── Estrellas brillantes (twinkle) ── */
@keyframes twinkleA {{
  0%,100% {{ opacity: 0.3; }}
  50%     {{ opacity: 0.75; }}
}}
@keyframes twinkleB {{
  0%,100% {{ opacity: 0.25; }}
  50%     {{ opacity: 0.65; }}
}}
@keyframes twinkleC {{
  0%,100% {{ opacity: 0.35; }}
  50%     {{ opacity: 0.70; }}
}}
@keyframes twinkleD {{
  0%,100% {{ opacity: 0.20; }}
  50%     {{ opacity: 0.60; }}
}}
@keyframes twinkleE {{
  0%,100% {{ opacity: 0.28; }}
  50%     {{ opacity: 0.68; }}
}}

.bday-twinkle {{
  position: fixed;
  width: 3px;
  height: 3px;
  border-radius: 50%;
  pointer-events: none;
  z-index: 1;
  background: rgba(241,237,228,1);
}}
.t1 {{ top:  8vh; left: 12vw; box-shadow: 0 0 6px 2px rgba(241,237,228,0.4); animation: twinkleA 4.2s ease-in-out infinite; animation-delay: 0s; }}
.t2 {{ top: 22vh; left: 78vw; box-shadow: 0 0 6px 2px rgba(241,237,228,0.3); animation: twinkleB 5.8s ease-in-out infinite; animation-delay: 1.1s; }}
.t3 {{ top: 55vh; left: 91vw; box-shadow: 0 0 6px 2px rgba(241,237,228,0.35); animation: twinkleC 4.9s ease-in-out infinite; animation-delay: 0.6s; }}
.t4 {{ top: 70vh; left:  5vw; box-shadow: 0 0 6px 2px rgba(241,237,228,0.3); animation: twinkleD 6.3s ease-in-out infinite; animation-delay: 2.4s; }}
.t5 {{ top: 40vh; left: 55vw; box-shadow: 0 0 6px 2px rgba(241,237,228,0.35); animation: twinkleE 5.1s ease-in-out infinite; animation-delay: 1.8s; }}

.bday-content {{
  position: relative;
  z-index: 2;
  width: 100%;
  padding-bottom: 80px;
}}

.bday-hero {{
  width: 100%;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 60px 40px;
  box-sizing: border-box;
  position: relative;
  overflow: hidden;
}}

/* ── Estrellas estáticas con seed (box-shadow en ::before) ── */
.bday-hero::before {{
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  /* 20 puntos fijos — posiciones derivadas manualmente, sin random en refresh */
  width: 1px;
  height: 1px;
  border-radius: 50%;
  background: transparent;
  box-shadow:
    120px  80px 0 1px rgba(241,237,228,0.40),
    340px 160px 0 1px rgba(241,237,228,0.28),
    210px 290px 0 2px rgba(241,237,228,0.22),
     55px 410px 0 1px rgba(241,237,228,0.32),
    480px  55px 0 1px rgba(241,237,228,0.25),
    620px 200px 0 2px rgba(241,237,228,0.20),
    700px 350px 0 1px rgba(241,237,228,0.35),
    780px  90px 0 1px rgba(241,237,228,0.30),
    870px 450px 0 2px rgba(241,237,228,0.22),
    950px 130px 0 1px rgba(241,237,228,0.28),
     30px 520px 0 1px rgba(241,237,228,0.20),
    150px 600px 0 2px rgba(241,237,228,0.25),
    390px 500px 0 1px rgba(241,237,228,0.38),
    560px 580px 0 1px rgba(241,237,228,0.20),
    820px 620px 0 2px rgba(241,237,228,0.22),
    260px  30px 0 1px rgba(241,237,228,0.33),
    440px 370px 0 1px rgba(241,237,228,0.27),
    680px 490px 0 1px rgba(241,237,228,0.24),
    900px 270px 0 2px rgba(241,237,228,0.18),
     95px 180px 0 1px rgba(241,237,228,0.35);
  z-index: 0;
}}

/* ── Viñeta sobre el hero: oscurece más los bordes para que el texto respire ── */
.bday-hero::after {{
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: radial-gradient(
    ellipse 65% 55% at 50% 50%,
    rgba(5, 10, 18, 0.10) 0%,
    rgba(5, 10, 18, 0.60) 100%
  );
  z-index: 0;
}}

/* Contenido del hero siempre encima de los pseudo-elementos */
.bday-hero > * {{
  position: relative;
  z-index: 1;
}}

.bday-h1 {{
  font-family: 'Fraunces', serif;
  font-size: clamp(3.5rem, 8vw, 7rem);
  font-weight: 500;
  line-height: 1.1;
  margin: 0 0 24px;
  color: #ff8fa3;
}}
.bday-eyebrow {{
  font-family: 'Karla', sans-serif;
  font-size: 0.78rem;
  font-weight: 500;
  letter-spacing: 3.5px;
  text-transform: uppercase;
  color: #7fd8e8;
  margin-bottom: 18px;
  opacity: 0.85;
}}
.bday-sub {{
  font-family: 'Karla', sans-serif;
  font-size: clamp(1.1rem, 2.2vw, 1.4rem);
  color: #f1ede4;
  letter-spacing: 1px;
  font-weight: 400;
  opacity: 0.9;
}}
.bday-scroll-cue {{
  margin-top: 32px;
  font-family: 'Karla', sans-serif;
  font-size: 0.82rem;
  color: #7fd8e8;
  letter-spacing: 0.5px;
  opacity: 0.7;
  animation: heroFloat 2s ease-in-out infinite;
}}
.bday-scroll-hint {{
  position: absolute;
  bottom: 40px;
  font-size: 1.5rem;
  color: #7fd8e8;
  animation: heroFloat 2s ease-in-out infinite;
  opacity: 0.7;
}}

@keyframes heroFloat {{
  0%,100% {{ transform: translateY(0); }}
  50%      {{ transform: translateY(-4px); }}
}}
@keyframes float {{
  0%,100% {{ transform: translateY(0); }}
  50%      {{ transform: translateY(-4px); }}
}}

.bday-timeline-section {{
  max-width: 800px;
  margin: 0 auto;
  padding: 80px 24px;
  position: relative;
}}
.bday-section-title {{
  font-family: 'Fraunces', serif;
  font-size: clamp(2rem, 4vw, 3rem);
  font-weight: 500;
  text-align: center;
  margin-bottom: 80px;
  color: #ff8fa3;
}}

.timeline-container {{
  position: relative;
  padding-left: 30px;
}}

.timeline-track-static {{
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 2px;
  background: rgba(127, 216, 232, 0.1);
  border-radius: 2px;
}}

.timeline-track-fill {{
  position: absolute;
  left: 0;
  top: 0;
  width: 2px;
  background: #7fd8e8;
  height: 0%; 
  border-radius: 2px;
  box-shadow: 0 0 8px rgba(127, 216, 232, 0.4);
}}

.timeline-comet {{
  position: absolute;
  left: -3px;
  top: 0;
  width: 8px;
  height: 8px;
  background: #f4c95d;
  border-radius: 50%;
  box-shadow: 0 0 15px 4px rgba(244, 201, 93, 0.6), 0 0 30px 8px rgba(127, 216, 232, 0.3);
  transform: translateY(-50%);
  z-index: 10;
}}

.timeline-flash {{
  position: absolute;
  left: -20px;
  width: 40px;
  height: 40px;
  background: radial-gradient(circle, rgba(244,201,93,0.8) 0%, rgba(244,201,93,0) 70%);
  border-radius: 50%;
  pointer-events: none;
  opacity: 0;
  z-index: 5;
  mix-blend-mode: screen;
}}

.bday-timeline-item {{
  position: relative;
  margin-bottom: 60px;
}}
.bday-timeline-dot {{
  position: absolute;
  left: -34px;
  top: 24px;
  width: 10px;
  height: 10px;
  background: #16324a;
  border: 2px solid rgba(127, 216, 232, 0.3);
  border-radius: 50%;
  z-index: 2;
  transition: all 0.3s ease;
}}
.dot-last {{
  border-color: #ff8fa3;
}}

.bday-timeline-item.active .bday-timeline-dot {{
  background: #f4c95d;
  border-color: #f4c95d;
  box-shadow: 0 0 12px rgba(244, 201, 93, 0.5);
}}

.bday-timeline-card {{
  background: rgba(22, 50, 74, 0.45);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(127, 216, 232, 0.15);
  border-radius: 16px;
  padding: clamp(20px, 4vw, 32px);
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.2);
}}

.bday-timeline-date {{
  font-family: 'Karla', sans-serif;
  font-size: 0.85rem;
  color: #7fd8e8;
  letter-spacing: 2px;
  text-transform: uppercase;
  margin-bottom: 8px;
  font-weight: 500;
}}
.bday-timeline-title {{
  font-family: 'Fraunces', serif;
  font-size: clamp(1.4rem, 2.5vw, 1.8rem);
  font-weight: 500;
  color: #ff8fa3;
  margin-bottom: 12px;
  line-height: 1.2;
}}
.bday-timeline-text {{
  font-family: 'Karla', sans-serif;
  font-size: clamp(1rem, 1.5vw, 1.1rem);
  color: #f1ede4;
  line-height: 1.7;
  opacity: 0.95;
  white-space: pre-line;
}}

.bday-closing {{
  text-align: center;
  padding: 80px 24px;
  max-width: 600px;
  margin: 0 auto;
}}
.bday-closing-text {{
  font-family: 'Fraunces', serif;
  font-size: clamp(1.4rem, 3vw, 1.8rem);
  color: #f1ede4;
  line-height: 1.6;
  font-weight: 500;
  margin-bottom: 30px;
}}
.bday-firma {{
  display: block;
  font-size: clamp(1.2rem, 2.5vw, 1.4rem);
  font-family: 'Karla', sans-serif;
  color: #7fd8e8;
  letter-spacing: 1px;
}}

.bday-btn {{
  display: block;
  margin: 0 auto;
  padding: 14px 40px;
  background: rgba(22, 50, 74, 0.8);
  border: 1px solid rgba(127, 216, 232, 0.3);
  border-radius: 50px;
  color: #f1ede4;
  font-family: 'Karla', sans-serif;
  font-size: 1.1rem;
  font-weight: 500;
  cursor: pointer;
  letter-spacing: 0.5px;
  transition: all 0.3s ease;
  backdrop-filter: blur(8px);
}}
.bday-btn:hover {{
  background: rgba(127, 216, 232, 0.15);
  border-color: rgba(127, 216, 232, 0.6);
  transform: translateY(-2px);
}}
.bday-tip {{
  display: none;
  margin: 16px auto 0;
  max-width: 350px;
  padding: 14px 20px;
  background: rgba(22, 50, 74, 0.6);
  border: 1px solid rgba(255, 143, 163, 0.3);
  border-radius: 12px;
  font-size: 0.95rem;
  color: #f1ede4;
  text-align: center;
  line-height: 1.5;
}}
</style>

<div id="bday-root">
  <!-- Overlay oscuro para legibilidad sobre la foto de galaxia -->
  <div id="bday-bg-overlay"></div>
  <!-- Estrellas brillantes: 5 puntos con twinkle -->
  <div class="bday-twinkle t1"></div>
  <div class="bday-twinkle t2"></div>
  <div class="bday-twinkle t3"></div>
  <div class="bday-twinkle t4"></div>
  <div class="bday-twinkle t5"></div>
  <!-- Canvas cometa ambiental -->
  <canvas id="bday-ambient-canvas"></canvas>
  <div class="bday-content">

    <div class="bday-hero">
      <p class="bday-eyebrow">21 de junio</p>
      <h1 class="bday-h1">Feliz cumpleaños,<br>mi niñita</h1>
      <p class="bday-sub">{APODOS_BANNER}</p>
      <div class="bday-scroll-cue">nuestra historia empieza aquí ↓</div>
    </div>

    <div class="bday-timeline-section" id="timeline-sec">
      <div class="bday-section-title">Nuestra historia</div>
      
      <div class="timeline-container" id="timeline-container">
        <div class="timeline-track-static" id="track-static"></div>
        <div class="timeline-track-fill" id="track-fill"></div>
        <div class="timeline-comet" id="comet"></div>
        
        {timeline_html}
      </div>
    </div>

    <div class="bday-closing">
      <p class="bday-closing-text">
        Hoy cumples un año más,<br>
        y yo sigo siendo el mismo tóxico de siempre,<br>
        pero tuyo uwu
      </p>
      <span class="bday-firma">Feliz cumpleaños, mi niñita.</span>
    </div>

    <div style="text-align:center;padding-bottom:70px;">
      <button class="bday-btn" onclick="bdayToggleTip()">Guardar recuerdo</button>
      <div class="bday-tip" id="bday-tip-box">
        Tómale una captura de pantalla —<br>quedará perfecta en tu galería uwu
      </div>
    </div>

  </div>
</div>

<script>
(function() {{
  var trackFill   = document.getElementById('track-fill');
  var comet       = document.getElementById('comet');
  var timelineContainer = document.getElementById('timeline-container');
  var items = document.querySelectorAll('.bday-timeline-item');
  var dots  = document.querySelectorAll('.bday-timeline-dot');
  var flashes = [];

  dots.forEach(function(dot) {{
     var flash = document.createElement('div');
     flash.className = 'timeline-flash';
     timelineContainer.appendChild(flash);
     flashes.push({{ el: flash, triggered: false, topOffset: 0 }});
  }});

  function updateTimeline() {{
    if (!timelineContainer) return;
    
    var containerRect = timelineContainer.getBoundingClientRect();
    var viewportHeight = window.innerHeight;
    
    var totalHeight = timelineContainer.offsetHeight;
    var startOffset = viewportHeight * 0.5;
    var distanceScrolled = startOffset - containerRect.top;
    
    var progressPx = Math.max(0, distanceScrolled);
    progressPx = Math.min(progressPx, totalHeight);
    var progressPct = (progressPx / totalHeight) * 100;
    
    trackFill.style.height = progressPct + '%';
    comet.style.top = progressPct + '%';
    
    items.forEach(function(item, i) {{
       var dotRect = dots[i].getBoundingClientRect();
       var dotTopRel = dotRect.top - containerRect.top + (dotRect.height / 2);
       
       flashes[i].topOffset = dotTopRel;
       flashes[i].el.style.top = (dotTopRel - 20) + 'px';
       
       if (progressPx >= dotTopRel) {{
          item.classList.add('active');
          if (!flashes[i].triggered) {{
             flashes[i].triggered = true;
             var f = flashes[i].el;
             f.style.transition = 'none';
             f.style.opacity = '1';
             f.style.transform = 'scale(0.5)';
             
             void f.offsetWidth;
             
             f.style.transition = 'all 0.6s cubic-bezier(0.1, 0.8, 0.3, 1)';
             f.style.opacity = '0';
             f.style.transform = 'scale(2.5)';
          }}
       }} else {{
          item.classList.remove('active');
          flashes[i].triggered = false;
       }}
    }});
  }}

  window.addEventListener('scroll', updateTimeline);
  window.addEventListener('resize', updateTimeline);
  setTimeout(updateTimeline, 100);

  window.bdayToggleTip = function() {{
    window.print();
    var t = document.getElementById('bday-tip-box');
    t.style.display = 'block';
  }};

  /* ═══════ COMETA AMBIENTAL ═══════ */
  (function() {{
    var ac = document.getElementById('bday-ambient-canvas');
    if (!ac) return;
    var actx = ac.getContext('2d');
    var AW, AH;
    function resizeAC() {{
      AW = ac.width  = window.innerWidth;
      AH = ac.height = window.innerHeight;
    }}
    resizeAC();
    window.addEventListener('resize', resizeAC);

    /* 3 rutas diagonales predefinidas (x0,y0 -> x1,y1), ~25° */
    var ROUTES = [
      {{ x0: -120, y0: 0.15, x1: 1.05, y1: 0.52 }},  /* arriba-izq a centro-der */
      {{ x0: -100, y0: 0.38, x1: 1.08, y1: 0.70 }},  /* centro-izq a abajo-der */
      {{ x0:  0.1, y0: -20,  x1: 0.85, y1: 0.55 }}   /* arriba diagonal empinada */
    ];

    var ambientRunning = false;

    function launchAmbientComet() {{
      if (ambientRunning) return;
      ambientRunning = true;

      var route = ROUTES[Math.floor(Math.random() * ROUTES.length)];
      /* Resolver coordenadas mezclando fijas y relativas al viewport */
      var sx = route.x0 < 1  ? route.x0 * AW  : route.x0;
      var sy = route.y0 < 1  ? route.y0 * AH  : route.y0;
      var ex = route.x1 > 1  ? route.x1 * AW  : route.x1 * AW;
      var ey = route.y1 < 1  ? route.y1 * AH  : route.y1;

      var dur   = 3200 + Math.random() * 800;  /* 3.2 - 4 s */
      var start = null;
      var TAIL  = 80;   /* px de cola */
      var FADE  = 0.15; /* primero y último 15% */

      function stepComet(ts) {{
        if (!start) start = ts;
        var p = Math.min((ts - start) / dur, 1);

        /* Opacidad: fade-in los primeros 15%, fade-out los últimos 15% */
        var alpha;
        if      (p < FADE)      alpha = p / FADE;
        else if (p > 1 - FADE)  alpha = (1 - p) / FADE;
        else                    alpha = 1;
        alpha = Math.max(0, Math.min(alpha, 1));

        var cx = sx + (ex - sx) * p;
        var cy = sy + (ey - sy) * p;

        /* Ángulo del trayecto */
        var angle = Math.atan2(ey - sy, ex - sx);
        var tx = cx - Math.cos(angle) * TAIL;
        var ty = cy - Math.sin(angle) * TAIL;

        actx.clearRect(0, 0, AW, AH);

        /* Cabeza */
        actx.save();
        actx.globalAlpha = alpha * 0.9;
        actx.beginPath();
        actx.arc(cx, cy, 2, 0, Math.PI * 2);
        actx.fillStyle = '#f4c95d';
        actx.shadowColor = '#f4c95d';
        actx.shadowBlur = 8;
        actx.fill();
        actx.restore();

        /* Cola degradada */
        var grad = actx.createLinearGradient(cx, cy, tx, ty);
        grad.addColorStop(0, 'rgba(244,201,93,' + (alpha * 0.6) + ')');
        grad.addColorStop(0.5, 'rgba(127,216,232,' + (alpha * 0.2) + ')');
        grad.addColorStop(1,   'rgba(127,216,232,0)');
        actx.save();
        actx.beginPath();
        actx.moveTo(cx, cy);
        actx.lineTo(tx, ty);
        actx.strokeStyle = grad;
        actx.lineWidth = 1.5;
        actx.globalAlpha = 1;
        actx.stroke();
        actx.restore();

        if (p < 1) {{
          requestAnimationFrame(stepComet);
        }} else {{
          actx.clearRect(0, 0, AW, AH);
          ambientRunning = false;
          /* Próxima aparición: 18-25 segundos */
          setTimeout(launchAmbientComet, 18000 + Math.random() * 7000);
        }}
      }}
      requestAnimationFrame(stepComet);
    }}

    /* Primera aparición: esperar 6s para no competir con la entrada */
    setTimeout(launchAmbientComet, 6000);
  }})();

}})();
</script>
'''

    overlay_clean = "\n".join(line.strip() for line in overlay.split("\n"))
    st.markdown(overlay_clean, unsafe_allow_html=True)


def main():
    st.set_page_config(
        page_title="Para mi niñita ☄️",
        page_icon="☄️",
        layout="centered",
        initial_sidebar_state="collapsed",
    )

    inject_global_css()

    if "estado" not in st.session_state:
        st.session_state["estado"] = "lock"

    estado = st.session_state["estado"]

    if estado == "lock":
        inject_button_styles("dark")
        render_lock()

    elif estado == "quiz":
        inject_button_styles("dark")
        render_quiz()

    elif estado == "reveal":
        render_reveal()

    else:
        st.session_state["estado"] = "lock"
        st.rerun()


if __name__ == "__main__":
    main()
