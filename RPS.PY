def player (prev_play, opponent_history=[]):
    if prev_play == "":
        opponent_history.clear()
        return "R"
    
    opponent_history.append(prev_play)

    counts ={
        "R" : opponent_history.count("R"),
        "P" : opponent_history.count("P"),
        "S" :opponent_history.count("S")
    }

    most_common = max(counts, key=counts.get)

    counter_moves={
        "R":"P",
        "P":"S",
        "S":"R"
    }

    return counter_moves[most_common]