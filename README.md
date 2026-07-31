# ⚔️ Chronicles of Eldoria (LLM D&D)

Un gioco di ruolo (RPG) in stile **Dungeons & Dragons** guidato da un LLM locale (**Gemma 3** tramite **Ollama**) e interfacciato con **Streamlit**.

Il Dungeon Master (DM) generativo narra la storia, gestisce le scelte del giocatore, mantiene la memoria del mondo e genera illustrazioni in stile ASCII Art.

---

## 🌟 Caratteristiche

- 🧙 **Creazione del Personaggio**: Scegli nome e classe (Guerriero, Mago, Ranger, Ladro, Paladino) con statistiche personalizzate.
- 🎲 **Sistema D20**: Tiri di dado integrati per azioni e combattimenti.
- 📜 **Memoria del Mondo (RAG/Extract)**: Salva automaticamente NPC incontrati, quest e luoghi rilevanti in un archivio locale.
- 🎨 **Interfaccia Grafica Curata**: Layout personalizzato in stile pergamena con musica d'ambiente e sfondo dinamico.
- 🌍 **Condivisione Online**: Integrazione con `pyngrok` per condividere la sessione di gioco via tunnel HTTP.

---

## 📋 Prerequisiti

1. **Python 3.9+** installato sul sistema.
2. **Ollama** installato e in esecuzione.
3. Modello **Gemma 3 (4B)** scaricato tramite Ollama.

 Scarica il modello con il seguente comando:
 ```bash
 ollama run gemma3:4b
 ```

---

## 🚀 Installazione e Avvio

### 1. Clona il repository
```bash
git clone https://github.com/tuo-username/LLM_DnD.git
cd LLM_DnD
```

### 2. Installa le dipendenze
È consigliato utilizzare un ambiente virtuale (`venv`):
```bash
python -m venv venv
# Su Windows:
venv\Scripts\activate
# Su Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Avvia il gioco
Puoi avviare l'interfaccia web Streamlit eseguendo:
```bash
streamlit run Code/app.py
```

In alternativa, se vuoi giocare in modalità CLI / Terminale:
```bash
python Code/main.py
```

---

## 📂 Struttura del Progetto

```
LLM_D&D/
├── assets/                  # Immagini di sfondo e colonne sonore
│   ├── forest.png
│   └── OST.mp3
├── Code/                    # Codice sorgente Python
│   ├── app.py               # Interfaccia Web Streamlit
│   ├── game.py              # Logica principale del motore di gioco
│   ├── gemma.py             # Integrazione con Ollama (Gemma 3)
│   ├── memory.py            # Gestione della memoria di gioco (CSV)
│   ├── memory_extractor.py  # Estrazione informazioni via LLM
│   ├── character.py         # Modello personaggio e classi
│   ├── combat.py            # Logica di combattimento
│   ├── dice.py              # Gestione tiri di dadi (D20)
│   ├── intent.py            # Rilevamento intenzione giocatore
│   └── main.py              # Versione CLI / Terminale
├── requirements.txt         # Dipendenze Python del progetto
├── .gitignore               # Configurazione file da ignorare in Git
└── README.md                # Documentazione del progetto
```

---

## 🛠️ Tecnologie Utilizzate

- **Streamlit**: Web UI reattiva.
- **Ollama / Gemma 3**: LLM locale per la narrazione.
- **Pyngrok**: Tunneling per il multiplayer remoto.
- **Python**: Core logic e data parsing.
