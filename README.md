# ⚔️ Chronicles of Eldoria (LLM D&D)

A **Dungeons & Dragons-inspired RPG** powered by a local **LLM (Gemma 3 through Ollama)** and integrated with **Streamlit**.

The generative Dungeon Master (DM) narrates the story, manages player choices, maintains world memory, and generates ASCII Art-style illustrations.

---

## 🌟 Features

* 🧙 **Character Creation**: Choose your name and class (Warrior, Mage, Ranger, Rogue, Paladin) with customized statistics.
* 🎲 **D20 System**: Integrated dice rolls for actions and combat encounters.
* 📜 **World Memory (RAG/Extract)**: Automatically stores encountered NPCs, quests, and relevant locations in a local archive.
* 🎨 **Custom Graphical Interface**: Immersive parchment-style layout with background music and dynamic visuals.
* 🌍 **Online Sharing**: Integration with `pyngrok` to share the game session through an HTTP tunnel.

---

## 📋 Requirements

1. **Python 3.9+** installed on your system.
2. **Ollama** installed and running.
3. **Gemma 3 (4B)** model downloaded through Ollama.

Download the model using:

```bash
ollama run gemma3:4b
```

---

## 🚀 Installation & Usage

### 1. Clone the repository

```bash
git clone https://github.com/your-username/gemma3-rpg-game.git
cd gemma3-rpg-game
```

### 2. Install dependencies

It is recommended to use a virtual environment (`venv`):

```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Launch the game

Start the Streamlit web interface:

```bash
streamlit run Code/app.py
```

Alternatively, you can play through the CLI / Terminal version:

```bash
python Code/main.py
```

---

## 📂 Project Structure

```
gemma3-rpg-game/
├── assets/                  # Background images and soundtrack
│   ├── forest.png
│   └── OST.mp3
├── Code/                    # Python source code
│   ├── app.py               # Streamlit web interface
│   ├── game.py              # Core game engine logic
│   ├── gemma.py             # Ollama integration (Gemma 3)
│   ├── memory.py            # Game memory management (CSV storage)
│   ├── memory_extractor.py  # LLM-based information extraction
│   ├── character.py         # Character model and classes
│   ├── combat.py            # Combat system logic
│   ├── dice.py              # Dice rolling mechanics (D20)
│   ├── intent.py            # Player intent detection
│   └── main.py              # CLI / Terminal version
├── requirements.txt         # Python dependencies
├── .gitignore               # Git ignored files configuration
└── README.md                # Project documentation
```

---

## 🛠️ Technologies Used

* **Streamlit**: Interactive web UI.
* **Ollama / Gemma 3**: Local LLM powering the narrative engine.
* **Pyngrok**: HTTP tunneling for remote session sharing.
* **Python**: Core logic, game mechanics and data processing.
