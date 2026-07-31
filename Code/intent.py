def detect_intent(action):

    action = action.lower()


    combat_words = [
        "attacco",
        "attaccare",
        "colpisco",
        "uccido",
        "spada",
        "arco",
        "lancio un incantesimo",
        "combattere",
        "lotto"
    ]


    dialogue_words = [
        "parlo",
        "chiedo",
        "rispondo",
        "convincere",
        "dialogo",
        "dico",
        "saluto"
    ]


    exploration_words = [
        "guardo",
        "esploro",
        "cerco",
        "cammino",
        "entro",
        "apro",
        "seguo",
        "osservo"
    ]



    for word in combat_words:

        if word in action:
            return "COMBATTIMENTO"



    for word in dialogue_words:

        if word in action:
            return "DIALOGO"



    for word in exploration_words:

        if word in action:
            return "ESPLORAZIONE"



    return "ESPLORAZIONE"