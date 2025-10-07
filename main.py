import pygame
import random
import sys

# --- INICIALIZACIÓN Y CONFIGURACIÓN ---
pygame.init()

# Configuración de la pantalla
ANCHO, ALTO = 800, 600
PANTALLA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("🎨 La Máquina de Colores 🎨")

# Reloj
RELOJ = pygame.time.Clock()

# Colores
BLANCO = (255, 255, 255)
NEGRO = (20, 20, 20)
COLOR_FONDO = (30, 30, 40) # Un fondo oscuro para resaltar los colores

# Colores del juego
COLORES_JUEGO = {
    "rojo": (255, 59, 48),
    "verde": (52, 199, 89),
    "azul": (0, 122, 255),
    "amarillo": (255, 204, 0)
}
LISTA_COLORES = list(COLORES_JUEGO.keys())

# Fuentes
FUENTE_GIGANTE = pygame.font.Font(None, 250)
FUENTE_GRANDE = pygame.font.Font(None, 80)
FUENTE_MEDIANA = pygame.font.Font(None, 50)
FUENTE_PEQUENA = pygame.font.Font(None, 30)

# --- VARIABLES DEL JUEGO ---
puntos = 100
try:
    with open("highscore_colores.txt", "r") as f:
        high_score = int(f.read())
except (FileNotFoundError, ValueError):
    high_score = 0

estado_juego = "apostando" # apostando -> generando -> resultado -> game_over
prediccion_jugador = None
resultado_generado = None

# Variables para la animación
tiempo_animacion = 0
duracion_animacion = 1000 # 1 segundo
tiempo_feedback = 0
duracion_feedback = 300 # 0.3 segundos

# Botones de predicción
botones_prediccion = {
    "rojo": pygame.Rect(100, 480, 150, 80),
    "verde": pygame.Rect(260, 480, 150, 80),
    "azul": pygame.Rect(420, 480, 150, 80),
    "amarillo": pygame.Rect(580, 480, 150, 80),
}

def dibujar_texto(texto, fuente, color, superficie, x, y, centrado=False):
    objeto_texto = fuente.render(texto, True, color)
    rect_texto = objeto_texto.get_rect()
    if centrado:
        rect_texto.center = (x, y)
    else:
        rect_texto.topleft = (x, y)
    superficie.blit(objeto_texto, rect_texto)

def reiniciar_juego():
    global puntos, estado_juego, prediccion_jugador, resultado_generado
    puntos = 100
    estado_juego = "apostando"
    prediccion_jugador = None
    resultado_generado = None

# --- BUCLE PRINCIPAL ---
while True:
    # --- MANEJO DE EVENTOS ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            with open("highscore_colores.txt", "w") as f:
                f.write(str(high_score))
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if estado_juego == "apostando":
                for color_nombre, rect in botones_prediccion.items():
                    if rect.collidepoint(event.pos):
                        prediccion_jugador = color_nombre
            
            if estado_juego == "game_over":
                 reiniciar_juego()

    # --- LÓGICA DEL JUEGO POR ESTADOS ---
    if estado_juego == "apostando" and prediccion_jugador is not None:
        estado_juego = "generando"
        resultado_generado = random.choice(LISTA_COLORES)
        tiempo_animacion = pygame.time.get_ticks()
        
    if estado_juego == "generando":
        if pygame.time.get_ticks() - tiempo_animacion > duracion_animacion:
            estado_juego = "resultado"
            tiempo_feedback = pygame.time.get_ticks()
            if prediccion_jugador == resultado_generado:
                puntos += 35
                if puntos > high_score:
                    high_score = puntos
            else:
                puntos -= 10
            
            if puntos <= 0:
                puntos = 0
                estado_juego = "game_over"
            
            # Guardamos la predicción un momento más para el feedback visual
            # y luego se resetea al final del estado 'resultado'

    if estado_juego == "resultado":
        if pygame.time.get_ticks() - tiempo_feedback > 2000:
            estado_juego = "apostando"
            prediccion_jugador = None # Reseteamos aquí

    # --- DIBUJADO EN PANTALLA ---
    PANTALLA.fill(COLOR_FONDO)

    # Mostrar puntuación y high score
    dibujar_texto(f"Puntos: {puntos}", FUENTE_MEDIANA, BLANCO, PANTALLA, 20, 20)
    dibujar_texto(f"Récord: {high_score}", FUENTE_PEQUENA, BLANCO, PANTALLA, 20, 70)
    
    # --- Dibujado de la "máquina" central ---
    maquina_rect = pygame.Rect(0, 0, 250, 250)
    maquina_rect.center = (ANCHO/2, ALTO/2 - 50)

    if estado_juego == "game_over":
        dibujar_texto("GAME OVER", FUENTE_GRANDE, COLORES_JUEGO["rojo"], PANTALLA, ANCHO/2, ALTO/2 - 50, centrado=True)
        dibujar_texto("Haz clic para jugar de nuevo", FUENTE_PEQUENA, BLANCO, PANTALLA, ANCHO/2, ALTO/2 + 30, centrado=True)

    elif estado_juego == "apostando":
        dibujar_texto("Elige un color:", FUENTE_MEDIANA, BLANCO, PANTALLA, ANCHO/2, 420, centrado=True)
        pygame.draw.rect(PANTALLA, NEGRO, maquina_rect, border_radius=25)
        dibujar_texto("?", FUENTE_GIGANTE, BLANCO, PANTALLA, maquina_rect.centerx, maquina_rect.centery, centrado=True)

    elif estado_juego == "generando":
        color_animacion = random.choice(LISTA_COLORES)
        pygame.draw.rect(PANTALLA, COLORES_JUEGO[color_animacion], maquina_rect, border_radius=25)

    elif estado_juego == "resultado":
        pygame.draw.rect(PANTALLA, COLORES_JUEGO[resultado_generado], maquina_rect, border_radius=25)
        
        # Feedback visual
        if pygame.time.get_ticks() - tiempo_feedback < duracion_feedback:
            overlay = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
            # Si acierta, usa el verde del juego. Si falla, usa el rojo del juego.
            color_feedback = COLORES_JUEGO["verde"] if prediccion_jugador == resultado_generado else COLORES_JUEGO["rojo"]
            overlay.fill((*color_feedback, 100)) # 100 es la opacidad (0-255)
            PANTALLA.blit(overlay, (0,0))
    
    # Dibujar botones de predicción
    if estado_juego != "game_over":
        for color_nombre, rect in botones_prediccion.items():
            color_base = COLORES_JUEGO[color_nombre]
            pygame.draw.rect(PANTALLA, color_base, rect, border_radius=15)
            
            if prediccion_jugador == color_nombre:
                pygame.draw.rect(PANTALLA, BLANCO, rect, width=6, border_radius=15)

    pygame.display.flip()
    RELOJ.tick(60)