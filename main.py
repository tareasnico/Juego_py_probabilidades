import pygame
import random
import sys

# --- INICIALIZACIÓN Y CONFIGURACIÓN ---
pygame.init()
PANTALLA = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Sube o Baja: Racha Ganadora")

# Colores y Fuentes
COLOR_FONDO = (30, 30, 30)
COLOR_MESA = (0, 80, 40)
BLANCO = (255, 255, 255)
NEGRO = (20, 20, 20)
ROJO = (200, 30, 30)
COLOR_CARTA = (240, 240, 240)
VERDE_BOTON = (40, 160, 80)
AZUL_BOTON = (40, 80, 160)
ROJO_BOTON = (180, 50, 50)
AMARILLO_ORO = (255, 215, 0)

# Fuentes
fuentes_disponibles = ['segoeuisymbol', 'dejavusans', 'arial', 'sans-serif']
nombre_fuente_carta = pygame.font.match_font(fuentes_disponibles)
FUENTE_TITULO = pygame.font.Font(None, 90)
FUENTE_GRANDE = pygame.font.Font(None, 80)
FUENTE_MEDIANA = pygame.font.Font(None, 50)
FUENTE_NORMAL = pygame.font.Font(None, 36)
FUENTE_CARTA_ESQUINA = pygame.font.Font(nombre_fuente_carta, 28)
FUENTE_CARTA_CENTRO = pygame.font.Font(nombre_fuente_carta, 80)

# Configuración del Juego
PALOS = {"♥": ROJO, "♦": ROJO, "♣": NEGRO, "♠": NEGRO}
VALORES = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
VALORES_NUMERICOS = {v: i for i, v in enumerate(VALORES)}

# --- CLASES Y FUNCIONES ---
class Mazo:
    def __init__(self):
        self.cartas = []
        self.crear()
    def crear(self):
        self.cartas = [{"valor": v, "palo": p} for v in VALORES for p in PALOS]
        random.shuffle(self.cartas)
    def repartir(self):
        if not self.cartas: self.crear()
        return self.cartas.pop()

def dibujar_carta(superficie, carta, x, y, oculta=False):
    ancho, alto = 120, 180
    rect_carta = pygame.Rect(x, y, ancho, alto)
    pygame.draw.rect(superficie, COLOR_CARTA, rect_carta, border_radius=10)
    pygame.draw.rect(superficie, NEGRO, rect_carta, width=3, border_radius=10)
    if not oculta:
        color_palo = PALOS[carta["palo"]]
        texto_esquina = f"{carta['valor']}{carta['palo']}"
        render_esquina_sup = FUENTE_CARTA_ESQUINA.render(texto_esquina, True, color_palo)
        superficie.blit(render_esquina_sup, (x + 10, y + 10))
        render_esquina_inf = pygame.transform.rotate(render_esquina_sup, 180)
        superficie.blit(render_esquina_inf, (x + ancho - render_esquina_inf.get_width() - 10, y + alto - render_esquina_inf.get_height() - 10))
        render_palo_centro = FUENTE_CARTA_CENTRO.render(carta["palo"], True, color_palo)
        superficie.blit(render_palo_centro, render_palo_centro.get_rect(center=rect_carta.center))
    else:
        reverso_rect = pygame.Rect(x + 10, y + 10, ancho - 20, alto - 20)
        pygame.draw.rect(superficie, AZUL_BOTON, reverso_rect, border_radius=8)

def dibujar_texto(texto, fuente, color, x, y, centrado=True):
    obj_texto = fuente.render(texto, True, color)
    rect_texto = obj_texto.get_rect(center=(x, y)) if centrado else obj_texto.get_rect(topleft=(x, y))
    PANTALLA.blit(obj_texto, rect_texto)

# --- VARIABLES GLOBALES DEL JUEGO ---
reloj = pygame.time.Clock()
estado_general = "menu_principal"
mazo = Mazo()
dinero = 500
apuesta_actual = 25
paso_apuesta = 5
ganancias_ronda = 0
carta_base = None
siguiente_carta = None
resultado_texto = ""
color_resultado = BLANCO
estado_ronda = "apostando"

def reiniciar_sesion_juego():
    global dinero, apuesta_actual, ganancias_ronda, carta_base, siguiente_carta, resultado_texto, estado_ronda, mazo
    dinero = 500
    apuesta_actual = 25
    ganancias_ronda = 0
    carta_base = None
    siguiente_carta = None
    resultado_texto = ""
    estado_ronda = "apostando"
    mazo = Mazo()

# --- BUCLE PRINCIPAL ---
while True:
    # --- Definición de Rects de Botones ---
    boton_jugar = pygame.Rect(250, 350, 300, 70)
    boton_instrucciones = pygame.Rect(250, 440, 300, 70)
    boton_salir = pygame.Rect(250, 530, 300, 70)
    boton_volver = pygame.Rect(300, 550, 200, 50)
    boton_rejugar = pygame.Rect(250, 400, 300, 70)
    boton_menu = pygame.Rect(250, 490, 300, 70)
    boton_menos_rect = pygame.Rect(340, 470, 50, 50)
    boton_mas_rect = pygame.Rect(520, 470, 50, 50)
    boton_apostar_rect = pygame.Rect(275, 530, 250, 60)
    boton_alto_rect = pygame.Rect(100, 450, 250, 80)
    boton_bajo_rect = pygame.Rect(450, 450, 250, 80)
    boton_cobrar_rect = pygame.Rect(300, 140, 200, 50)
    boton_apostar_denuevo_rect = pygame.Rect(275, 500, 250, 60)
    
    # ### ESTRUCTURA DE EVENTOS CORREGIDA Y CENTRALIZADA ###
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if estado_general == "menu_principal":
                if boton_jugar.collidepoint(event.pos):
                    reiniciar_sesion_juego()
                    estado_general = "sesion_juego"
                if boton_instrucciones.collidepoint(event.pos):
                    estado_general = "instrucciones"
                if boton_salir.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()

            elif estado_general == "instrucciones":
                if boton_volver.collidepoint(event.pos):
                    estado_general = "menu_principal"

            elif estado_general == "game_over":
                if boton_rejugar.collidepoint(event.pos):
                    reiniciar_sesion_juego()
                    estado_general = "sesion_juego"
                if boton_menu.collidepoint(event.pos):
                    estado_general = "menu_principal"

            elif estado_general == "sesion_juego":
                if estado_ronda == "apostando":
                    if boton_apostar_rect.collidepoint(event.pos) and dinero >= apuesta_actual and apuesta_actual > 0:
                        dinero -= apuesta_actual
                        ganancias_ronda = apuesta_actual
                        carta_base = mazo.repartir()
                        siguiente_carta = None
                        resultado_texto = ""
                        estado_ronda = "jugando"
                    elif boton_mas_rect.collidepoint(event.pos) and apuesta_actual + paso_apuesta <= dinero:
                        apuesta_actual += paso_apuesta
                    elif boton_menos_rect.collidepoint(event.pos) and apuesta_actual - paso_apuesta >= 5:
                        apuesta_actual -= paso_apuesta
                
                elif estado_ronda == "jugando":
                    eleccion = None
                    if boton_alto_rect.collidepoint(event.pos): eleccion = "alto"
                    if boton_bajo_rect.collidepoint(event.pos): eleccion = "bajo"
                    if eleccion:
                        siguiente_carta = mazo.repartir()
                        acierto = False
                        if eleccion == "alto" and VALORES_NUMERICOS[siguiente_carta["valor"]] > VALORES_NUMERICOS[carta_base["valor"]]: acierto = True
                        if eleccion == "bajo" and VALORES_NUMERICOS[siguiente_carta["valor"]] < VALORES_NUMERICOS[carta_base["valor"]]: acierto = True
                        if acierto:
                            ganancias_ronda *= 2
                            resultado_texto = "¡CORRECTO!"
                            color_resultado = VERDE_BOTON
                        else:
                            ganancias_ronda = 0
                            resultado_texto = "¡INCORRECTO! (O Empate)"
                            color_resultado = ROJO
                        estado_ronda = "resuelto"
                
                elif estado_ronda == "resuelto":
                    if "CORRECTO" in resultado_texto:
                        if boton_cobrar_rect.collidepoint(event.pos):
                            dinero += ganancias_ronda
                            ganancias_ronda = 0
                            estado_ronda = "apostando"
                            resultado_texto = ""
                        elif boton_alto_rect.collidepoint(event.pos) or boton_bajo_rect.collidepoint(event.pos):
                            carta_base = siguiente_carta
                            siguiente_carta = None
                            resultado_texto = ""
                            estado_ronda = "jugando"
                    elif "INCORRECTO" in resultado_texto:
                        if boton_apostar_denuevo_rect.collidepoint(event.pos):
                            estado_ronda = "apostando"
                            resultado_texto = ""
                            if dinero < 5: estado_general = "game_over"
    
    # --- LÓGICA DE DIBUJADO ---
    PANTALLA.fill(COLOR_FONDO)
    
    if estado_general == "menu_principal":
        dibujar_texto("Sube o Baja", FUENTE_TITULO, BLANCO, 400, 150)
        dibujar_texto("Racha Ganadora", FUENTE_TITULO, AMARILLO_ORO, 400, 220)
        pygame.draw.rect(PANTALLA, VERDE_BOTON, boton_jugar, border_radius=15)
        pygame.draw.rect(PANTALLA, AZUL_BOTON, boton_instrucciones, border_radius=15)
        pygame.draw.rect(PANTALLA, ROJO_BOTON, boton_salir, border_radius=15)
        dibujar_texto("Jugar", FUENTE_MEDIANA, BLANCO, 400, 385)
        dibujar_texto("Instrucciones", FUENTE_MEDIANA, BLANCO, 400, 475)
        dibujar_texto("Salir", FUENTE_MEDIANA, BLANCO, 400, 565)

    elif estado_general == "instrucciones":
        dibujar_texto("Instrucciones", FUENTE_GRANDE, BLANCO, 400, 80)
        instrucciones = [
            "1. Elige tu apuesta usando los botones '+' y '-'.",
            "2. Presiona 'INICIAR RONDA'. Se mostrará una carta.",
            "3. Adivina si la siguiente carta será MÁS ALTA o MÁS BAJA.",
            "4. Si aciertas, tus ganancias se duplican.",
            "5. Puedes 'COBRAR' tus ganancias o arriesgarte a seguir.",
            "6. Si fallas o empatas, pierdes todo lo de la racha.",
            "El As (A) es la carta más alta."
        ]
        for i, texto in enumerate(instrucciones):
            dibujar_texto(texto, FUENTE_NORMAL, BLANCO, 400, 180 + i * 50)
        pygame.draw.rect(PANTALLA, AZUL_BOTON, boton_volver, border_radius=10)
        dibujar_texto("Volver", FUENTE_MEDIANA, BLANCO, 400, 575)

    elif estado_general == "game_over":
        dibujar_texto("GAME OVER", FUENTE_TITULO, ROJO, 400, 200)
        dibujar_texto("Te has quedado sin dinero", FUENTE_MEDIANA, BLANCO, 400, 300)
        pygame.draw.rect(PANTALLA, VERDE_BOTON, boton_rejugar, border_radius=15)
        pygame.draw.rect(PANTALLA, AZUL_BOTON, boton_menu, border_radius=15)
        dibujar_texto("Jugar de Nuevo", FUENTE_MEDIANA, BLANCO, 400, 435)
        dibujar_texto("Menú Principal", FUENTE_MEDIANA, BLANCO, 400, 525)

    elif estado_general == "sesion_juego":
        pygame.draw.rect(PANTALLA, COLOR_MESA, (20, 120, 760, 460), border_radius=20)
        dibujar_texto(f"Dinero: ${dinero}", FUENTE_MEDIANA, BLANCO, 150, 50)
        dibujar_texto(f"Ganando en racha: ${ganancias_ronda}", FUENTE_MEDIANA, AMARILLO_ORO, 550, 50)
        if carta_base: dibujar_carta(PANTALLA, carta_base, 200, 200)
        if siguiente_carta: dibujar_carta(PANTALLA, siguiente_carta, 480, 200)
        elif estado_ronda in ["jugando", "resuelto"]: dibujar_carta(PANTALLA, {}, 480, 200, oculta=True)

        if estado_ronda == "apostando":
            dibujar_texto("APUESTA:", FUENTE_MEDIANA, BLANCO, 240, 490)
            pygame.draw.rect(PANTALLA, ROJO_BOTON, boton_menos_rect, border_radius=10)
            dibujar_texto("-", FUENTE_GRANDE, BLANCO, 365, 495)
            dibujar_texto(f"${apuesta_actual}", FUENTE_MEDIANA, BLANCO, 455, 495)
            pygame.draw.rect(PANTALLA, VERDE_BOTON, boton_mas_rect, border_radius=10)
            dibujar_texto("+", FUENTE_GRANDE, BLANCO, 545, 495)
            if dinero >= apuesta_actual and apuesta_actual > 0:
                pygame.draw.rect(PANTALLA, AZUL_BOTON, boton_apostar_rect, border_radius=15)
                dibujar_texto("INICIAR RONDA", FUENTE_MEDIANA, BLANCO, 400, 560)
            else:
                dibujar_texto("APUESTA INVÁLIDA", FUENTE_MEDIANA, ROJO, 400, 560)
                if dinero < 5: estado_general = "game_over"
        elif estado_ronda == "jugando":
            pygame.draw.rect(PANTALLA, ROJO_BOTON, boton_alto_rect, border_radius=15)
            dibujar_texto("MÁS ALTO", FUENTE_MEDIANA, BLANCO, 225, 490)
            pygame.draw.rect(PANTALLA, AZUL_BOTON, boton_bajo_rect, border_radius=15)
            dibujar_texto("MÁS BAJO", FUENTE_MEDIANA, BLANCO, 575, 490)
        elif estado_ronda == "resuelto":
            dibujar_texto(resultado_texto, FUENTE_GRANDE, color_resultado, 400, 410)
            if "CORRECTO" in resultado_texto:
                pygame.draw.rect(PANTALLA, ROJO_BOTON, boton_alto_rect, border_radius=15)
                dibujar_texto("MÁS ALTO", FUENTE_MEDIANA, BLANCO, 225, 490)
                pygame.draw.rect(PANTALLA, AZUL_BOTON, boton_bajo_rect, border_radius=15)
                dibujar_texto("MÁS BAJO", FUENTE_MEDIANA, BLANCO, 575, 490)
                pygame.draw.rect(PANTALLA, AMARILLO_ORO, boton_cobrar_rect, border_radius=10)
                dibujar_texto("COBRAR", FUENTE_MEDIANA, NEGRO, 400, 165)
            elif "INCORRECTO" in resultado_texto:
                pygame.draw.rect(PANTALLA, VERDE_BOTON, boton_apostar_denuevo_rect, border_radius=15)
                dibujar_texto("Apostar de Nuevo", FUENTE_MEDIANA, BLANCO, 400, 530)
                
    pygame.display.flip()
    reloj.tick(60)