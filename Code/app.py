import streamlit as st
import base64
import os
import sys
from pyngrok import ngrok
from streamlit.components.v1 import html

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

from game import Game


# =========================
# CONFIG
# =========================

st.set_page_config(
    page_title="Chronicles of Eldoria",
    layout="wide"
)


# =========================
# SFONDO
# =========================

def set_background(image_path):

    with open(image_path, "rb") as img:

        encoded = base64.b64encode(
            img.read()
        ).decode()


    css = f"""
    <style>

    .stApp {{

        background-image:

        linear-gradient(
            rgba(0,0,0,0.55),
            rgba(0,0,0,0.55)
        ),

        url(
        "data:image/png;base64,{encoded}"
        );

        background-size: cover;
        background-position:center;
        background-attachment:fixed;

    }}


    .block-container {{

        background:
        rgba(30,20,10,0.55);

        border-radius:25px;

        padding:30px;

    }}


    .parchment {{

        background:
        rgba(255,240,200,0.85);

        color:#3b2a14;

        padding:25px;

        border-radius:20px;

        font-family:Georgia, serif;

    }}

    </style>
    """

    st.markdown(
        css,
        unsafe_allow_html=True
    )



# =========================
# MUSICA
# =========================

def music_player(audio_file):

    with open(audio_file,"rb") as f:

        audio_bytes = f.read()


    encoded = base64.b64encode(
        audio_bytes
    ).decode()


    audio_html = f"""

    <audio id="bgmusic" autoplay loop controls>

        <source
        src="data:audio/mp3;base64,{encoded}"
        type="audio/mp3">

    </audio>


    <script>

    const audio =
    document.getElementById("bgmusic");

    audio.volume = 0.3;

    audio.play();

    </script>

    """


    html(
        audio_html,
        height=80
    )



# =========================
# SESSION STATE
# =========================

if "game" not in st.session_state:

    st.session_state.game = Game()


if "music_on" not in st.session_state:

    st.session_state.music_on = False


if "share_url" not in st.session_state:

    st.session_state.share_url = None



game = st.session_state.game



# =========================
# ASSET
# =========================

ASSETS_DIR = os.path.normpath(os.path.join(BASE_DIR, "..", "assets"))

set_background(
    os.path.join(ASSETS_DIR, "forest.png")
)



if st.session_state.music_on:

    music_player(
        os.path.join(ASSETS_DIR, "OST.mp3")
    )



# =========================
# SIDEBAR
# =========================

st.sidebar.title(
    "🎮 Menu"
)



# =========================
# NGROK
# =========================

st.sidebar.subheader(
    "🌍 Condivisione"
)


if st.sidebar.button(
    "Apri gioco online"
):

    if st.session_state.share_url is None:

        tunnel = ngrok.connect(
            8501
        )

        st.session_state.share_url = str(
            tunnel
        )


    st.sidebar.success(
        st.session_state.share_url
    )



if st.sidebar.button(
    "Chiudi condivisione"
):

    ngrok.kill()

    st.session_state.share_url = None

    st.sidebar.warning(
        "Tunnel chiuso"
    )



# =========================
# MUSICA
# =========================

st.sidebar.subheader(
    "🎵 Musica"
)


if st.session_state.music_on:


    if st.sidebar.button(
        "⏹️ Stop musica"
    ):

        st.session_state.music_on = False

        st.rerun()


else:


    if st.sidebar.button(
        "▶️ Avvia musica"
    ):

        st.session_state.music_on = True

        st.rerun()



# =========================
# NUOVA AVVENTURA
# =========================

if st.sidebar.button(
    "🆕 Nuova avventura"
):

    game.world_memory.clear_memory()

    st.session_state.game = Game()

    st.rerun()



# =========================
# CREAZIONE PERSONAGGIO
# =========================

if game.character is None:


    st.title(
        "⚔️ Chronicles of Eldoria"
    )


    st.subheader(
        "🧙 Crea il tuo eroe"
    )


    name = st.text_input(
        "Nome personaggio"
    )


    char_class = st.selectbox(

        "Classe",

        [
            "Guerriero",
            "Mago",
            "Ranger",
            "Ladro",
            "Paladino"
        ]

    )


    if st.button(
        "🔥 Inizia avventura"
    ):


        if name:


            game.create_character(
                name,
                char_class
            )

            st.rerun()


        else:

            st.warning(
                "Inserisci un nome"
            )


    st.stop()



# =========================
# GIOCO
# =========================

st.title(
    "⚔️ Chronicles of Eldoria"
)


st.caption(
    f"🎭 Stato: {game.state}"
)



col1,col2 = st.columns(
    [2,1]
)



# =========================
# STORIA
# =========================

with col1:


    st.subheader(
        "🌲 Foresta di Eldoria"
    )


    st.markdown(
    """
    <div class="parchment">

    📜 <b>Diario dell'avventura</b>

    </div>
    """,
    unsafe_allow_html=True
    )


    # TEXT ART

    if hasattr(game,"current_art"):

        if game.current_art:

            st.code(
                game.current_art,
                language=""
            )


    # STORIA GEMMA

    for msg in game.history:

        st.write(msg)



# =========================
# PERSONAGGIO
# =========================

with col2:


    char = game.character


    st.subheader(
        "🧙 Personaggio"
    )


    st.metric(
        "❤️ Vita",
        f"{char.hp}/{char.max_hp}"
    )


    st.progress(
        char.hp / char.max_hp
    )


    st.write(
        f"⭐ Livello: {char.level}"
    )


    st.write(
        f"🪙 Oro: {char.gold}"
    )



    # STATO

    st.subheader(
        "🎭 Stato"
    )


    if game.state == "COMBATTIMENTO":

        st.error(
            "⚔️ COMBATTIMENTO"
        )


    elif game.state == "DIALOGO":

        st.info(
            "💬 DIALOGO"
        )


    elif game.state == "ESPLORAZIONE":

        st.success(
            "🌲 ESPLORAZIONE"
        )


    else:

        st.write(
            game.state
        )



    # LUOGO

    st.subheader(
        "📍 Luogo"
    )


    if hasattr(game,"current_scene"):

        st.write(
            game.current_scene
        )

    else:

        st.write(
            "Foresta di Eldoria"
        )



    # DADO

    st.subheader(
        "🎲 Ultimo tiro"
    )


    if game.last_roll:

        st.metric(
            "D20",
            game.last_roll
        )

    else:

        st.write(
            "Nessun tiro"
        )



    # STATS

    st.subheader(
        "📊 Caratteristiche"
    )


    stats = {

        "⚔️ Forza": char.strength,

        "🏹 Destrezza": char.dexterity,

        "🧠 Intelligenza": char.intelligence,

        "🛡️ Costituzione": char.constitution,

        "✨ Carisma": char.charisma

    }


    for k,v in stats.items():

        st.write(
            f"{k}: {v}"
        )



    # INVENTARIO

    st.subheader(
        "🎒 Inventario"
    )


    for item in char.inventory:

        st.write(
            f"• {item}"
        )



# =========================
# AZIONE
# =========================

def send_action():

    action = st.session_state.action


    if action:

        game.play(
            action
        )

        st.session_state.action = ""

        st.rerun()



st.text_input(

    "Cosa vuoi fare?",

    key="action",

    on_change=send_action

)


if st.button(
    "🎲 Agisci"
):

    send_action()