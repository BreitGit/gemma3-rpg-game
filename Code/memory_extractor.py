import json
import re



def extract_memory(llm, scene):


    prompt = f"""

Sei l'archivista del mondo fantasy RPG
"Cronache di Eldoria".

Devi analizzare la scena generata dal Dungeon Master.


SCENA:

{scene}



Estrai SOLO informazioni che saranno utili
nel futuro della storia.


Ricorda:

- NPC importanti
- nemici ricorrenti
- alleati
- luoghi scoperti
- missioni attive
- promesse o eventi importanti


NON salvare:

- descrizioni ambientali temporanee
- dettagli inutili
- frasi narrative



Rispondi SOLO con JSON valido.


Formato obbligatorio:

{{
    "npc": [
        {{
            "name":"",
            "description":"",
            "relation":"",
            "information":""
        }}
    ],

    "quests": [
        {{
            "name":"",
            "description":"",
            "status":""
        }}
    ],

    "locations": [
        {{
            "name":"",
            "description":"",
            "discovered":true
        }}
    ]
}}

Se non trovi nulla usa array vuoti.

"""



    response = llm.ask(prompt)



    try:


        # prova JSON diretto

        memory = json.loads(response)


    except:


        try:

            # cerca il blocco JSON nella risposta

            match = re.search(
                r"\{.*\}",
                response,
                re.DOTALL
            )


            if match:

                memory = json.loads(
                    match.group()
                )

            else:

                raise Exception()


        except:


            memory = {
                "npc":[],
                "quests":[],
                "locations":[]
            }




    # sicurezza struttura

    if "npc" not in memory:

        memory["npc"] = []


    if "quests" not in memory:

        memory["quests"] = []


    if "locations" not in memory:

        memory["locations"] = []



    return memory