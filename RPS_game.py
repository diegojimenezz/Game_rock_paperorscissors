def quincy(prev_play, opponent_history=[]):
    """Quincy es un jugador que sigue un patrón fijo"""
    if prev_play == "":
        opponent_history.clear()
    else:
        opponent_history.append(prev_play)
    
    # Patrón que Quincy sigue
    pattern = ["R", "P", "S", "R"]
    return pattern[len(opponent_history) % len(pattern)]


def play(player_func, opponent_func, num_games, verbose=False):
    """
    Simula un juego de Rock-Paper-Scissors entre dos jugadores.
    
    Args:
        player_func: Función del jugador 1
        opponent_func: Función del jugador 2
        num_games: Número de rondas a jugar
        verbose: Si es True, muestra cada ronda
    
    Returns:
        Diccionario con las estadísticas del juego
    """
    player_wins = 0
    opponent_wins = 0
    draws = 0
    
    prev_player_move = ""
    prev_opponent_move = ""
    
    for game in range(num_games):
        # Obtener movimientos de cada jugador
        player_move = player_func(prev_opponent_move)
        opponent_move = opponent_func(prev_player_move)
        
        # Determinar ganador
        if player_move == opponent_move:
            draws += 1
            result = "EMPATE"
        elif (player_move == "R" and opponent_move == "S") or \
             (player_move == "P" and opponent_move == "R") or \
             (player_move == "S" and opponent_move == "P"):
            player_wins += 1
            result = "GANA PLAYER"
        else:
            opponent_wins += 1
            result = "GANA OPPONENT"
        
        if verbose:
            print(f"Ronda {game + 1}: Player {player_move} vs Opponent {opponent_move} - {result}")
        
        prev_player_move = player_move
        prev_opponent_move = opponent_move
    
    stats = {
        "player_wins": player_wins,
        "opponent_wins": opponent_wins,
        "draws": draws,
        "total_games": num_games
    }
    
    if verbose:
        print("\n=== RESULTADOS FINALES ===")
        print(f"Player: {player_wins} victorias")
        print(f"Opponent: {opponent_wins} victorias")
        print(f"Empates: {draws}")
    
    return stats
