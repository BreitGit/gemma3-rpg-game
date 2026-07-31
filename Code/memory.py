import csv
import os


class WorldMemory:


    def __init__(self):

        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.folder = os.path.join(base_dir, "data", "current_session")

        os.makedirs(
            self.folder,
            exist_ok=True
        )


        self.npc_file = os.path.join(
            self.folder,
            "npc.csv"
        )


        self.quest_file = os.path.join(
            self.folder,
            "quests.csv"
        )


        self.location_file = os.path.join(
            self.folder,
            "locations.csv"
        )


        self.init_files()



    # =====================
    # CREAZIONE FILE
    # =====================

    def init_files(self):

        files = [

            (
                self.npc_file,
                [
                    "name",
                    "description",
                    "relation",
                    "information"
                ]
            ),

            (
                self.quest_file,
                [
                    "name",
                    "description",
                    "status"
                ]
            ),

            (
                self.location_file,
                [
                    "name",
                    "description",
                    "discovered"
                ]
            )

        ]


        for file, headers in files:

            if not os.path.exists(file):

                with open(
                    file,
                    "w",
                    newline="",
                    encoding="utf-8"
                ) as f:

                    writer = csv.writer(f)

                    writer.writerow(headers)



    # =====================
    # NPC
    # =====================

    def add_npc(self, npc):


        # evita duplicati

        existing = self.get_npcs()


        for old in existing:

            if old["name"] == npc["name"]:
                return



        with open(
            self.npc_file,
            "a",
            newline="",
            encoding="utf-8"
        ) as f:


            writer = csv.writer(f)


            writer.writerow(
                [
                    npc["name"],
                    npc["description"],
                    npc["relation"],
                    npc["information"]
                ]
            )



    def get_npcs(self):

        npcs = []


        if not os.path.exists(self.npc_file):

            return npcs



        with open(
            self.npc_file,
            encoding="utf-8"
        ) as f:


            reader = csv.DictReader(f)


            for row in reader:

                npcs.append(row)



        return npcs



    # =====================
    # UPDATE GENERALE
    # =====================

    def update_memory(self, memory):


        if "npc" in memory:


            for npc in memory["npc"]:


                if npc["name"]:

                    self.add_npc(npc)




    # =====================
    # CONTEXT PER GEMMA
    # =====================

    def get_memory_text(self):


        text = ""



        npcs = self.get_npcs()



        if npcs:


            text += "\nNPC conosciuti:\n"



            for npc in npcs:


                text += f"""

- {npc['name']}

  Descrizione:
  {npc['description']}

  Relazione:
  {npc['relation']}

  Informazioni:
  {npc['information']}

"""



        return text



    # =====================
    # RESET AVVENTURA
    # =====================

    def clear_memory(self):


        files = [

            self.npc_file,
            self.quest_file,
            self.location_file

        ]



        for file in files:


            if os.path.exists(file):

                os.remove(file)



        self.init_files()