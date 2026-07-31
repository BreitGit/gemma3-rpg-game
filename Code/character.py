class Character:

    def __init__(self,name,char_class):

        self.name=name
        self.char_class=char_class


        self.level=1
        self.gold=10


        if char_class=="Guerriero":

            self.strength=16
            self.dexterity=10
            self.intelligence=8
            self.constitution=16
            self.charisma=10

            self.max_hp=40


        elif char_class=="Mago":

            self.strength=8
            self.dexterity=10
            self.intelligence=18
            self.constitution=10
            self.charisma=12

            self.max_hp=25


        elif char_class=="Ranger":

            self.strength=12
            self.dexterity=18
            self.intelligence=12
            self.constitution=12
            self.charisma=10

            self.max_hp=30


        elif char_class=="Ladro":

            self.strength=12
            self.dexterity=18
            self.intelligence=12
            self.constitution=10
            self.charisma=14

            self.max_hp=28


        elif char_class=="Paladino":

            self.strength=16
            self.dexterity=10
            self.intelligence=10
            self.constitution=16
            self.charisma=16

            self.max_hp=38


        self.hp=self.max_hp


        self.inventory=[
            "Equipaggiamento iniziale"
        ]