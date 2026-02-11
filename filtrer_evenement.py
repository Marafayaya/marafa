def filtrer_evenement(Ev, f=10):
    dernier_auto = {}
    resultat = []
    for Timestamp, user_id in Ev:
        if user_id not in dernier_auto:
            resultat.append(True)
            dernier_auto[user_id] = Timestamp
        else:
            delta = Timestamp - dernier_auto[user_id]
            if delta >= f:
                resultat.append(True)
                dernier_auto[user_id] = Timestamp
            else:
                resultat.append(False)
    return resultat