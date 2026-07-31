import random


def roll_d20():

    return random.randint(1,20)



def class_attack(character, enemy):


    roll=roll_d20()



    # GUERRIERO

    if character.char_class=="Guerriero":

        hit = roll + 3

        damage=random.randint(5,10)



    # MAGO

    elif character.char_class=="Mago":

        hit = roll + 4

        damage=random.randint(8,16)



    # RANGER

    elif character.char_class=="Ranger":

        hit = roll + 4

        damage=random.randint(4,9)



    # LADRO

    elif character.char_class=="Ladro":

        hit = roll + 5

        damage=random.randint(3,8)

        if roll==20:

            damage*=3



    # PALADINO

    elif character.char_class=="Paladino":

        hit = roll + 3

        damage=random.randint(5,9)



    if hit>=12:


        enemy.take_damage(
            damage
        )


        return {

            "success":True,
            "roll":roll,
            "damage":damage

        }


    return {

        "success":False,
        "roll":roll,
        "damage":0

    }