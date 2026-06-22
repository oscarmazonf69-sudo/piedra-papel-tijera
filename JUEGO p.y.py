# ==========================================
# JUEGO: PIEDRA, PAPEL O TIJERA
# ==========================================

print("--- ¡BIENVENIDO AL JUEGO! ---")

# 1. Ingresar opciones
jugador1 = input("Jugador 1 - Ingresa tu opción (Piedra, Papel o Tijera): ").strip().lower()
jugador2 = input("Jugador 2 - Ingresa tu opción (Piedra, Papel o Tijera): ").strip().lower()

# Lista de opciones válidas
opciones_validas = ["piedra", "papel", "tijera"]

if jugador1 not in opciones_validas or jugador2 not in opciones_validas:
    print("Error: Uno de los jugadores ingresó una opción inválida. Usa Piedra, Papel o Tijera.")

# 2. ¿Opciones iguales?
elif jugador1 == jugador2:
    print("\nResultado: ¡Empate!")

# 3. Si no son iguales, aplicamos la lógica de tu diagrama
else:
    # Nota del diagrama: Piedra gana a Tijera, Tijera gana a Papel, Papel gana a Piedra
    if (jugador1 == "piedra" and jugador2 == "tijera") or \
       (jugador1 == "tijera" and jugador2 == "papel") or \
       (jugador1 == "papel" and jugador2 == "piedra"):
        
        print("\nResultado: ¡Jugador 1 gana!")
    else:
        print("\nResultado: ¡Jugador 2 gana!")

print("--- FIN DEL JUEGO ---")
