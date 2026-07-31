from gemma import Gemma
from character import Character
from intent import detect_intent
from memory import WorldMemory
from memory_extractor import extract_memory
import random


class Game:


    def __init__(self):

        self.llm = Gemma()
        self.character = None
        self.history = []
        self.state = "INTRO"
        self.last_roll = None
        self.last_event = None
        # ASCII ART corrente
        self.current_art = ""
        # stato scena
        self.current_scene = "FORESTA"
        # memoria temporanea
        self.world_memory = WorldMemory()



    # ==========================
    # CREAZIONE PERSONAGGIO
    # ==========================

    def create_character(self, name, char_class):

        self.character = Character(
            name,
            char_class
        )


        intro = self.start_game()


        memory_update = extract_memory(
            self.llm,
            intro
        )


        self.world_memory.update_memory(
            memory_update
        )


        self.history.append(
            f"📜 DM: {intro}"
        )


        return intro



    # ==========================
    # INTRO
    # ==========================

    def start_game(self):


        prompt = f"""

Sei il Dungeon Master di un RPG fantasy chiamato
"Chronicles of Eldoria".

Personaggio:

Nome:
{self.character.name}

Classe:
{self.character.char_class}


Crea l'introduzione dell'avventura.


Rispondi nel formato:


[ART]

ASCII art della scena.

Regole:
- massimo 15 righe
- massimo 50 caratteri per riga


[STORIA]

Introduzione narrativa.


[STATO]

Una sola parola:

FORESTA
TAVERNA
DUNGEON
CASTELLO

"""


        response = self.llm.ask(prompt)


        self.extract_scene_data(response)


        return self.extract_story(response)



    # ==========================
    # AZIONE GIOCATORE
    # ==========================

    def play(self, action):


        self.state = detect_intent(action)



        self.last_roll = random.randint(
            1,
            20
        )



        prompt = f"""

Sei il Dungeon Master di
"Chronicles of Eldoria".


STATO:

{self.state}


D20:

{self.last_roll}


Personaggio:

Nome:
{self.character.name}

Classe:
{self.character.char_class}



Memoria mondo:

{self.world_memory.get_memory_text()}



Azione giocatore:

{action}



Regole:

- In combattimento usa il D20.
- Nei dialoghi ricorda gli NPC.
- In esplorazione descrivi luoghi.
- Mantieni continuità.



Rispondi inserendo [ART]. [STORIA], [STATO] prima della relativa risposta:


[ART]

ASCII art della scena.

Massimo:
15 righe
50 caratteri per riga



[STORIA]

Continua la storia.



[STATO]

Una parola:

FORESTA
TAVERNA
DUNGEON
CASTELLO
COMBATTIMENTO

"""


        response = self.llm.ask(prompt)



        # salva ART e stato

        self.extract_scene_data(response)



        story = self.extract_story(response)



        # aggiorna memoria

        if self.state in [
            "DIALOGO",
            "ESPLORAZIONE"
        ]:


            memory_update = extract_memory(
                self.llm,
                story
            )


            self.world_memory.update_memory(
                memory_update
            )



        self.history.append(
            f"🧙 Tu: {action}"
        )


        self.history.append(
            f"📜 DM: {story}"
        )


        return story



    # ==========================
    # PARSER RISPOSTA GEMMA
    # ==========================

    def extract_scene_data(self, response):


        self.current_art = ""


        if "[ART]" in response:


            art = response.split("[ART]")[1]


            if "[STORIA]" in art:

                art = art.split("[STORIA]")[0]


            self.current_art = art.strip()



        if "[STATO]" in response:


            scene = response.split("[STATO]")[1]


            self.current_scene = (
                scene
                .strip()
                .split("\n")[0]
                .upper()
            )



    def extract_story(self, response):


        story = response


        if "[STORIA]" in response:


            story = response.split("[STORIA]")[1]


            if "[STATO]" in story:

                story = story.split("[STATO]")[0]


        return story.strip()



    # ==========================
    # CHIUSURA SESSIONE
    # ==========================

    def close_session(self):


        print("🧹 Pulizia memoria sessione...")


        self.world_memory.clear_memory()


        print("✅ Memoria cancellata")