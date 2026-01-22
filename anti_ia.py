import streamlit as st
import random
from datetime import datetime
import base64
from gtts import gTTS
import os
import tempfile

# Configuración de la página
st.set_page_config(
    page_title="Yachay Kichwa",
    page_icon="🎓",
    layout="wide"
)

# Datos del vocabulario
# Datos del vocabulario con colores RGB
COLORES_RGB = {
    "Azul": "#0000FF",
    "Celeste": "#87CEEB",
    "Amarillo claro": "#FFFFE0",
    "Verde claro": "#90EE90",
    "Amarillo": "#FFFF00",
    "Naranja": "#FFA500",
    "Morado": "#800080",
    "Café - Marrón": "#8B4513",
    "Rojo": "#FF0000",
    "Plomo": "#808080",
    "Rosado": "#FFC0CB",
    "Verde": "#008000",
    "Negro": "#000000",
    "Azul marino": "#000080",
    "Blanco": "#FFFFFF"
}

VOCABULARIO = {
    "Colores": [
        {"kichwa": "Ankas", "castellano": "Azul", "color": "#0000FF"},
        {"kichwa": "Chawa ankas", "castellano": "Celeste", "color": "#87CEEB"},
        {"kichwa": "Chawa killu", "castellano": "Amarillo claro", "color": "#FFFFE0"},
        {"kichwa": "Chawa waylla", "castellano": "Verde claro", "color": "#90EE90"},
        {"kichwa": "Killu", "castellano": "Amarillo", "color": "#FFFF00"},
        {"kichwa": "Kishpu", "castellano": "Naranja", "color": "#FFA500"},
        {"kichwa": "Maywa", "castellano": "Morado", "color": "#800080"},
        {"kichwa": "Paku", "castellano": "Café - Marrón", "color": "#8B4513"},
        {"kichwa": "Puka", "castellano": "Rojo", "color": "#FF0000"},
        {"kichwa": "Suku", "castellano": "Plomo", "color": "#808080"},
        {"kichwa": "Waminsi", "castellano": "Rosado", "color": "#FFC0CB"},
        {"kichwa": "Waylla", "castellano": "Verde", "color": "#008000"},
        {"kichwa": "Yana", "castellano": "Negro", "color": "#000000"},
        {"kichwa": "Yanalla ankas", "castellano": "Azul marino", "color": "#000080"},
        {"kichwa": "Yurak", "castellano": "Blanco", "color": "#FFFFFF"}
    ],
    "Vestimenta": [
        {"kichwa": "Anaku", "castellano": "Anaco"},
        {"kichwa": "Chumpi", "castellano": "Faja"},
        {"kichwa": "Churana", "castellano": "Ropa"},
        {"kichwa": "Kunkallina", "castellano": "Bufanda"},
        {"kichwa": "Kushma", "castellano": "Saco"},
        {"kichwa": "Pachallina", "castellano": "Bayeta"},
        {"kichwa": "Llawtu", "castellano": "Corona"},
        {"kichwa": "Maki-watana", "castellano": "Manilla, pulsera"},
        {"kichwa": "Mama chumpi", "castellano": "Faja-madre"},
        {"kichwa": "Muchiku", "castellano": "Sombrero"},
        {"kichwa": "Muntira", "castellano": "Gorra"},
        {"kichwa": "Pakcha", "castellano": "Sábana"},
        {"kichwa": "Pintu", "castellano": "Camisa"},
        {"kichwa": "Pintu ushuta", "castellano": "Medias"},
        {"kichwa": "Raku kushma", "castellano": "Abrigo"},
        {"kichwa": "Ushuta", "castellano": "Zapato"}
    ],
    "Animales": [
        {"kichwa": "Allku", "castellano": "Perro"},
        {"kichwa": "Amaru", "castellano": "Serpiente"},
        {"kichwa": "Anka", "castellano": "Gallinazo"},
        {"kichwa": "Añanku", "castellano": "Hormiga"},
        {"kichwa": "Añas", "castellano": "Zorro, mofeta"},
        {"kichwa": "Apankura", "castellano": "Cangrejo"},
        {"kichwa": "Atallpa", "castellano": "Gallina"},
        {"kichwa": "Atuk", "castellano": "Lobo"},
        {"kichwa": "Challuwa", "castellano": "Pez"},
        {"kichwa": "Chita", "castellano": "Chivo"},
        {"kichwa": "Chucha", "castellano": "Raposa"},
        {"kichwa": "Chuchi", "castellano": "Pollo"},
        {"kichwa": "Chukuri", "castellano": "Comadreja"},
        {"kichwa": "Kuchi", "castellano": "Cerdo"},
        {"kichwa": "kukulli", "castellano": "Paloma"},
        {"kichwa": "Kulta", "castellano": "Pato"},
        {"kichwa": "Kuntur", "castellano": "Cóndor"},
        {"kichwa": "Kuykinga", "castellano": "Curiquingue"},
        {"kichwa": "Kuru", "castellano": "Gusano"},
        {"kichwa": "Kushillu", "castellano": "Mono"},
        {"kichwa": "Kuskunku", "castellano": "Búho"},
        {"kichwa": "Kuy", "castellano": "Cuy / conejillo de indias"},
        {"kichwa": "Kuyka", "castellano": "Lombriz"},
        {"kichwa": "llama", "castellano": "Llama, oveja"},
        {"kichwa": "Lulun", "castellano": "Huevo"},
        {"kichwa": "Mi si", "castellano": "Gato"},
        {"kichwa": "Puma", "castellano": "Puma"},
        {"kichwa": "Ukucha", "castellano": "Ratón"},
        {"kichwa": "Uru", "castellano": "Araña"},
        {"kichwa": "Usa", "castellano": "Piojo"},
        {"kichwa": "Wakra", "castellano": "Ganado"},
        {"kichwa": "Waksa", "castellano": "Lagartija"}
    ],
    "Números": [
        {"kichwa": "illak", "castellano": "0 - cero"},
        {"kichwa": "Shuk", "castellano": "1 - Uno"},
        {"kichwa": "Ishkay", "castellano": "2 - Dos"},
        {"kichwa": "Kimsa", "castellano": "3 - Tres"},
        {"kichwa": "Chusku", "castellano": "4 - Cuatro"},
        {"kichwa": "Pichka", "castellano": "5 - Cinco"},
        {"kichwa": "Sukta", "castellano": "6 - Seis"},
        {"kichwa": "Kanchis", "castellano": "7 - Siete"},
        {"kichwa": "Pusak", "castellano": "8 - Ocho"},
        {"kichwa": "Iskun", "castellano": "9 - Nueve"},
        {"kichwa": "Chunka", "castellano": "10 - Diez"},
        {"kichwa": "Chunka shuk", "castellano": "11 - Once"},
        {"kichwa": "Ishkay chunka", "castellano": "20 - Veinte"},
        {"kichwa": "Kimsa chunka", "castellano": "30 - Treinta"},
        {"kichwa": "Chusku chunka", "castellano": "40 - Cuarenta"},
        {"kichwa": "Pichka chunka", "castellano": "50 - Cincuenta"},
        {"kichwa": "Patsak", "castellano": "100 - cien"}
    ]
}

# Inicializar estado de sesión
if 'modo' not in st.session_state:
    st.session_state.modo = "menu"
if 'categoria' not in st.session_state:
    st.session_state.categoria = None
if 'puntos' not in st.session_state:
    st.session_state.puntos = 0
if 'vidas' not in st.session_state:
    st.session_state.vidas = 3
if 'preguntas_contestadas' not in st.session_state:
    st.session_state.preguntas_contestadas = 0
if 'pregunta_actual' not in st.session_state:
    st.session_state.pregunta_actual = None
if 'opciones' not in st.session_state:
    st.session_state.opciones = []
if 'racha' not in st.session_state:
    st.session_state.racha = 0
if 'mejor_racha' not in st.session_state:
    st.session_state.mejor_racha = 0
if 'mostrar_referencias' not in st.session_state:
    st.session_state.mostrar_referencias = False
if 'dificultad' not in st.session_state:
    st.session_state.dificultad = "Normal"
if 'tiempo_respuesta' not in st.session_state:
    st.session_state.tiempo_respuesta = []
if 'modo_juego' not in st.session_state:
    st.session_state.modo_juego = "Clásico"
if 'tiempo_limite' not in st.session_state:
    st.session_state.tiempo_limite = None
if 'combo_multiplier' not in st.session_state:
    st.session_state.combo_multiplier = 1
if 'power_ups' not in st.session_state:
    st.session_state.power_ups = {'eliminar_2': 2, 'tiempo_extra': 1, 'segunda_oportunidad': 1}
if 'desafio_diario' not in st.session_state:
    st.session_state.desafio_diario = 0
if 'nivel' not in st.session_state:
    st.session_state.nivel = 1
if 'xp' not in st.session_state:
    st.session_state.xp = 0
if 'logros' not in st.session_state:
    st.session_state.logros = []
if 'respuesta_bloqueada' not in st.session_state:
    st.session_state.respuesta_bloqueada = False
if 'preguntas_usadas' not in st.session_state:
    st.session_state.preguntas_usadas = []
if 'todas_preguntas_agotadas' not in st.session_state:
    st.session_state.todas_preguntas_agotadas = False

# Función para calcular XP y nivel
def calcular_nivel():
    nivel = int(st.session_state.xp / 100) + 1
    xp_para_siguiente = (nivel * 100) - st.session_state.xp
    return nivel, xp_para_siguiente

def desbloquear_logro(nombre_logro, descripcion):
    if nombre_logro not in st.session_state.logros:
        st.session_state.logros.append(nombre_logro)
        st.balloons()
        st.success(f"🏆 ¡Logro desbloqueado! {nombre_logro}: {descripcion}")

# Función para reproducir audio
def reproducir_audio(texto, lang='es'):
    try:
        tts = gTTS(text=texto, lang=lang, slow=False)
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as fp:
            temp_file = fp.name
            tts.save(temp_file)
        
        with open(temp_file, 'rb') as audio_file:
            audio_bytes = audio_file.read()
        
        os.unlink(temp_file)
        
        audio_base64 = base64.b64encode(audio_bytes).decode()
        audio_html = f'''
            <audio autoplay>
                <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
            </audio>
        '''
        st.markdown(audio_html, unsafe_allow_html=True)
    except:
        st.warning("⚠️ No se pudo reproducir el audio")

# Función para generar nueva pregunta
def generar_pregunta():
    datos = VOCABULARIO[st.session_state.categoria]
    
    # Filtrar preguntas que no se han usado
    preguntas_disponibles = [item for item in datos 
                            if item['kichwa'] not in st.session_state.preguntas_usadas]
    
    # Si no hay preguntas disponibles, reiniciar el pool o marcar como completado
    if not preguntas_disponibles:
        st.session_state.todas_preguntas_agotadas = True
        # Reiniciar preguntas usadas para permitir repetición
        st.session_state.preguntas_usadas = []
        preguntas_disponibles = datos
        st.info("🎉 ¡Has completado todas las palabras! Comenzando nuevo ciclo...")
    else:
        st.session_state.todas_preguntas_agotadas = False
    
    # Seleccionar pregunta aleatoria de las disponibles
    correcta = random.choice(preguntas_disponibles)
    
    # Marcar como usada
    st.session_state.preguntas_usadas.append(correcta['kichwa'])
    
    # Ajustar número de opciones según dificultad y modo
    if st.session_state.modo_juego == "Desafío Extremo":
        num_opciones = 8
    elif st.session_state.dificultad == "Difícil":
        num_opciones = 6
    elif st.session_state.dificultad == "Normal":
        num_opciones = 4
    else:
        num_opciones = 3
    
    # Generar opciones incorrectas
    incorrectas = [item for item in datos if item['kichwa'] != correcta['kichwa']]
    
    # Asegurar que haya suficientes opciones
    num_opciones_incorrectas = min(num_opciones - 1, len(incorrectas))
    opciones_incorrectas = random.sample(incorrectas, num_opciones_incorrectas)
    
    # Combinar y mezclar opciones
    todas_opciones = opciones_incorrectas + [correcta]
    random.shuffle(todas_opciones)
    
    st.session_state.pregunta_actual = correcta
    st.session_state.opciones = todas_opciones
    st.session_state.tiempo_inicio = datetime.now()
    st.session_state.respuesta_bloqueada = False
    
    # Establecer tiempo límite según modo
    if st.session_state.modo_juego == "Contrarreloj":
        st.session_state.tiempo_limite = 15
    elif st.session_state.modo_juego == "Desafío Extremo":
        st.session_state.tiempo_limite = 10
    else:
        st.session_state.tiempo_limite = None

# Función para verificar respuesta
def verificar_respuesta(seleccionada):
    if st.session_state.respuesta_bloqueada:
        return
    
    st.session_state.respuesta_bloqueada = True
    tiempo_transcurrido = (datetime.now() - st.session_state.tiempo_inicio).total_seconds()
    st.session_state.tiempo_respuesta.append(tiempo_transcurrido)
    
    if seleccionada['kichwa'] == st.session_state.pregunta_actual['kichwa']:
        # Calcular puntos con múltiples bonificaciones
        puntos_base = 10
        
        # Bonificación por velocidad
        if tiempo_transcurrido < 3:
            bonus_velocidad = 15
            velocidad_msg = "⚡ ULTRA RÁPIDO!"
        elif tiempo_transcurrido < 5:
            bonus_velocidad = 10
            velocidad_msg = "🚀 MUY RÁPIDO!"
        elif tiempo_transcurrido < 8:
            bonus_velocidad = 5
            velocidad_msg = "💨 RÁPIDO"
        else:
            bonus_velocidad = 0
            velocidad_msg = ""
        
        # Bonificación por racha (combo)
        if st.session_state.racha >= 10:
            st.session_state.combo_multiplier = 3.0
            combo_msg = "🔥 COMBO x3!"
        elif st.session_state.racha >= 5:
            st.session_state.combo_multiplier = 2.0
            combo_msg = "🔥 COMBO x2!"
        else:
            st.session_state.combo_multiplier = 1.0
            combo_msg = ""
        
        # Bonificación por dificultad
        if st.session_state.dificultad == "Difícil":
            bonus_dificultad = 5
        elif st.session_state.modo_juego == "Desafío Extremo":
            bonus_dificultad = 10
        else:
            bonus_dificultad = 0
        
        # Calcular puntos totales
        puntos_sin_multiplicar = puntos_base + bonus_velocidad + bonus_dificultad
        puntos_ganados = int(puntos_sin_multiplicar * st.session_state.combo_multiplier)
        
        # XP independiente de puntos
        xp_ganado = 20 + (st.session_state.racha * 2)
        
        st.session_state.puntos += puntos_ganados
        st.session_state.xp += xp_ganado
        st.session_state.racha += 1
        
        if st.session_state.racha > st.session_state.mejor_racha:
            st.session_state.mejor_racha = st.session_state.racha
        
        st.session_state.preguntas_contestadas += 1
        st.session_state.historial.append({
            'pregunta': st.session_state.pregunta_actual['kichwa'],
            'correcta': True,
            'puntos': puntos_ganados,
            'tiempo': tiempo_transcurrido,
            'xp': xp_ganado
        })
        
        # Verificar logros
        if st.session_state.racha == 5:
            desbloquear_logro("Primera Racha", "Consigue 5 respuestas correctas seguidas")
        elif st.session_state.racha == 10:
            desbloquear_logro("Racha Imparable", "Consigue 10 respuestas correctas seguidas")
        elif st.session_state.racha == 20:
            desbloquear_logro("Maestro Kichwa", "Consigue 20 respuestas correctas seguidas")
        
        if tiempo_transcurrido < 3:
            desbloquear_logro("Velocidad de Rayo", "Responde en menos de 3 segundos")
        
        if st.session_state.puntos >= 500:
            desbloquear_logro("Acumulador", "Consigue 500 puntos")
        
        # Verificar si completó todas las palabras de la categoría
        total_palabras = len(VOCABULARIO[st.session_state.categoria])
        if len(st.session_state.preguntas_usadas) >= total_palabras and not st.session_state.todas_preguntas_agotadas:
            desbloquear_logro(f"Dominio de {st.session_state.categoria}", 
                            f"Completaste todas las {total_palabras} palabras de {st.session_state.categoria}")
        
        # Mensaje de éxito
        mensaje_principal = f"✅ ¡CORRECTO! +{puntos_ganados} pts | +{xp_ganado} XP"
        mensaje_detalles = f"{velocidad_msg} {combo_msg}".strip()
        
        st.success(f"{mensaje_principal}\n{mensaje_detalles}")
        
        # Regenerar power-ups aleatoriamente
        if random.random() < 0.1:  # 10% de probabilidad
            power_up = random.choice(['eliminar_2', 'tiempo_extra', 'segunda_oportunidad'])
            st.session_state.power_ups[power_up] += 1
            st.info(f"🎁 ¡Power-up obtenido! {power_up.replace('_', ' ').title()}")
        
        # Esperar un momento antes de generar la siguiente pregunta
        import time
        time.sleep(0.5)
        generar_pregunta()
        
    else:
        # Respuesta incorrecta
        usar_segunda_oportunidad = False
        
        if st.session_state.power_ups['segunda_oportunidad'] > 0:
            if st.checkbox("💚 Usar Segunda Oportunidad (te quedan " + 
                          str(st.session_state.power_ups['segunda_oportunidad']) + ")", 
                          key=f"segunda_oportunidad_{datetime.now().timestamp()}"):
                usar_segunda_oportunidad = True
        
        if usar_segunda_oportunidad:
            st.session_state.power_ups['segunda_oportunidad'] -= 1
            st.warning("💚 Segunda oportunidad usada. ¡Intenta de nuevo!")
            st.session_state.respuesta_bloqueada = False
            # Restar el tiempo usado para que no afecte la siguiente respuesta
            st.session_state.tiempo_inicio = datetime.now()
        else:
            st.session_state.vidas -= 1
            st.session_state.racha = 0
            st.session_state.combo_multiplier = 1.0
            st.session_state.historial.append({
                'pregunta': st.session_state.pregunta_actual['kichwa'],
                'correcta': False,
                'respuesta_correcta': st.session_state.pregunta_actual['castellano'],
                'tiempo': tiempo_transcurrido
            })
            
            if st.session_state.vidas > 0:
                st.error(f"❌ Incorrecto. La respuesta era: **{st.session_state.pregunta_actual['castellano']}**")
                # Pausa breve para que el usuario vea el mensaje
                import time
                time.sleep(0.5)
                # Generar siguiente pregunta automáticamente
                generar_pregunta()
            else:
                st.session_state.modo = "fin_juego"

# Función para reiniciar juego
def reiniciar_juego():
    st.session_state.puntos = 0
    st.session_state.vidas = 3
    st.session_state.preguntas_contestadas = 0
    st.session_state.racha = 0
    st.session_state.combo_multiplier = 1.0
    st.session_state.historial = []
    st.session_state.tiempo_respuesta = []
    st.session_state.preguntas_usadas = []  # Limpiar preguntas usadas
    st.session_state.todas_preguntas_agotadas = False
    generar_pregunta()

def usar_power_up_eliminar():
    if st.session_state.power_ups['eliminar_2'] > 0 and len(st.session_state.opciones) > 2:
        st.session_state.power_ups['eliminar_2'] -= 1
        # Eliminar 2 opciones incorrectas
        opciones_incorrectas = [op for op in st.session_state.opciones 
                               if op['kichwa'] != st.session_state.pregunta_actual['kichwa']]
        a_eliminar = random.sample(opciones_incorrectas, min(2, len(opciones_incorrectas)))
        st.session_state.opciones = [op for op in st.session_state.opciones if op not in a_eliminar]
        st.success("🎯 ¡Eliminaste 2 opciones incorrectas!")

def usar_power_up_tiempo():
    if st.session_state.power_ups['tiempo_extra'] > 0 and st.session_state.tiempo_limite:
        st.session_state.power_ups['tiempo_extra'] -= 1
        st.session_state.tiempo_limite += 10
        st.success("⏰ ¡Añadiste 10 segundos extra!")

# CSS personalizado - Optimizado para móvil
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: clamp(2em, 8vw, 3.5em);
        font-weight: bold;
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4, #45B7D1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2em;
        padding: 0 0.5em;
    }
    .subtitle {
        text-align: center;
        font-size: clamp(1em, 4vw, 1.2em);
        color: #666;
        margin-bottom: 2em;
        padding: 0 1em;
    }
    .stat-card {
        padding: clamp(1em, 3vw, 1.5em);
        border-radius: 10px;
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 0.5em;
    }
    .stat-value {
        font-size: clamp(1.5em, 5vw, 2.5em);
        font-weight: bold;
        margin: 0.2em 0;
    }
    .stat-label {
        font-size: clamp(0.7em, 2.5vw, 0.9em);
        opacity: 0.9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        padding: clamp(0.8em, 2.5vw, 1em);
        font-size: clamp(0.9em, 3vw, 1.1em);
        font-weight: bold;
        transition: all 0.3s;
        min-height: 48px;
    }
    
    /* Mejoras para móvil */
    @media (max-width: 768px) {
        .main-title {
            font-size: 2.5em;
        }
        .stat-card {
            padding: 1em 0.5em;
        }
        .stat-value {
            font-size: 1.8em;
        }
        .stButton>button {
            padding: 1.2em 0.5em;
            font-size: 1em;
        }
        /* Hacer columnas responsive */
        [data-testid="column"] {
            min-width: 0 !important;
        }
    }
    
    /* Ocultar decoraciones de Streamlit en móvil */
    @media (max-width: 768px) {
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
    }
</style>
""", unsafe_allow_html=True)

# MENÚ PRINCIPAL
if st.session_state.modo == "menu":
    st.markdown('<h1 class="main-title">🎓 YACHAY KICHWA</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Aprende Kichwa de forma divertida e interactiva</p>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Diseño responsive
    st.markdown("### 🎮 Modos de Juego")
    
    # Botón Juego de Preguntas
    col1, col2, col3 = st.columns([1, 6, 1])
    with col2:
        if st.button("🎯 Juego de Preguntas", use_container_width=True, type="primary", key="btn_juego_main"):
            st.session_state.modo = "seleccionar_categoria"
            st.rerun()
        
        if st.button("📚 Diccionario", use_container_width=True, key="btn_dict_main"):
            st.session_state.modo = "diccionario"
            st.rerun()
        
        if st.button("📊 Estadísticas", use_container_width=True, key="btn_stats_main"):
            st.session_state.modo = "estadisticas"
            st.rerun()
    
    st.markdown("---")
    
    # Información del juego
    with st.expander("📖 ¿Cómo jugar?", expanded=False):
        st.info("""
        1. Selecciona una categoría
        2. Lee la palabra en Kichwa
        3. Elige la traducción correcta
        4. ¡Gana puntos y mantén tu racha!
        
        **Sistema de puntos:**
        - Respuesta correcta: 10 puntos + bonificación de racha
        - Bonus de velocidad: +5 pts (<5s) o +3 pts (<10s)
        - 3 vidas por partida
        - Acumula rachas para multiplicar tus puntos
        """)
    
    st.markdown("---")
    
    # Referencias y créditos
    with st.expander("📚 Referencias y Recursos"):
        st.markdown("""
        ### Sobre el Kichwa
        
        El **Kichwa** (o Quechua) es una lengua indígena hablada por millones de personas en los Andes de Sudamérica, 
        principalmente en Ecuador, Perú, Bolivia y Colombia. Es una de las lenguas originarias más importantes de América.
        
        ### Importancia cultural:
        Aprender Kichwa ayuda a preservar una cultura milenaria y fortalece la identidad 
        de los pueblos originarios andinos. ¡Cada palabra que aprendes mantiene viva esta lengua ancestral!
        
        ---
        💡 **Dato importante:** El Kichwa es lengua oficial en Ecuador junto al español.
        """)
    
    # Configuración
    with st.expander("⚙️ Configuración del Juego"):
        st.markdown("#### 🎯 Nivel de dificultad:")
        dificultad = st.radio(
            "Selecciona:",
            ["Fácil", "Normal", "Difícil"],
            index=1,
            horizontal=True,
            label_visibility="collapsed"
        )
        st.session_state.dificultad = dificultad
        
        st.info(f"""
        **{dificultad}:**
        - Fácil: 3 opciones
        - Normal: 4 opciones  
        - Difícil: 6 opciones + bonus pts
        """)
        
        st.markdown("#### 🎮 Modo de Juego:")
        modo_juego = st.radio(
            "Selecciona:",
            ["Clásico", "Contrarreloj", "Desafío Extremo"],
            index=0,
            horizontal=False,
            label_visibility="collapsed"
        )
        st.session_state.modo_juego = modo_juego
        
        st.info(f"""
        **{modo_juego}:**
        - Clásico: Sin límite de tiempo
        - Contrarreloj: 15s por pregunta
        - Desafío Extremo: 10s + 8 opciones!
        """)

# SELECCIÓN DE CATEGORÍA
elif st.session_state.modo == "seleccionar_categoria":
    st.markdown('<h1 class="main-title">Selecciona una Categoría</h1>', unsafe_allow_html=True)
    
    if st.button("⬅️ Volver al menú", key="volver_menu_cat"):
        st.session_state.modo = "menu"
        st.rerun()
    
    st.markdown("---")
    
    # Botones más grandes y claros
    categorias = [
        ("🎨 COLORES", "Colores", "15 palabras", "#FF6B6B"),
        ("🐾 ANIMALES", "Animales", "32 palabras", "#4ECDC4"),
        ("👕 VESTIMENTA", "Vestimenta", "16 palabras", "#95E1D3"),
        ("🔢 NÚMEROS", "Números", "17 palabras", "#FFD93D")
    ]
    
    for emoji_titulo, cat_key, num_palabras, color in categorias:
        if st.button(f"{emoji_titulo}\n{num_palabras}", use_container_width=True, key=f"btn_cat_{cat_key}"):
            st.session_state.categoria = cat_key
            st.session_state.modo = "juego"
            reiniciar_juego()
            st.rerun()

# MODO JUEGO
elif st.session_state.modo == "juego":
    # Calcular nivel
    nivel_actual, xp_necesario = calcular_nivel()
    st.session_state.nivel = nivel_actual
    
    # Header con estadísticas mejoradas
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.markdown(f"""
        <div class="stat-card" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
            <div class="stat-label">💎 Puntos</div>
            <div class="stat-value">{st.session_state.puntos}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        vidas_emoji = "❤️" * st.session_state.vidas + "🖤" * (3 - st.session_state.vidas)
        st.markdown(f"""
        <div class="stat-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
            <div class="stat-label">Vidas</div>
            <div class="stat-value">{vidas_emoji}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        combo_color = "#FF6B6B" if st.session_state.combo_multiplier >= 3 else "#FFD93D" if st.session_state.combo_multiplier >= 2 else "#43e97b"
        st.markdown(f"""
        <div class="stat-card" style="background: linear-gradient(135deg, {combo_color} 0%, {combo_color} 100%);">
            <div class="stat-label">🔥 Racha x{st.session_state.combo_multiplier}</div>
            <div class="stat-value">{st.session_state.racha}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="stat-card" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
            <div class="stat-label">⭐ Nivel {st.session_state.nivel}</div>
            <div class="stat-value">{st.session_state.xp} XP</div>
            <div class="stat-label" style="font-size: 0.7em;">{xp_necesario} para subir</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col5:
        st.markdown(f"""
        <div class="stat-card" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
            <div class="stat-label">✓ Preguntas</div>
            <div class="stat-value">{st.session_state.preguntas_contestadas}</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Power-ups
    st.markdown("---")
    st.markdown("### 🎁 Power-Ups Disponibles")
    
    # Responsive para móvil
    cols = st.columns(3)
    
    with cols[0]:
        if st.button(f"🎯 Eliminar 2\n({st.session_state.power_ups['eliminar_2']})", 
                    disabled=st.session_state.power_ups['eliminar_2'] == 0,
                    use_container_width=True,
                    key="btn_powerup_eliminar"):
            usar_power_up_eliminar()
            st.rerun()
    
    with cols[1]:
        if st.button(f"⏰ +10seg\n({st.session_state.power_ups['tiempo_extra']})", 
                    disabled=st.session_state.power_ups['tiempo_extra'] == 0 or st.session_state.tiempo_limite is None,
                    use_container_width=True,
                    key="btn_powerup_tiempo"):
            usar_power_up_tiempo()
            st.rerun()
    
    with cols[2]:
        st.button(f"💚 2da chance\n({st.session_state.power_ups['segunda_oportunidad']})", 
                 disabled=True,
                 use_container_width=True,
                 help="Se usa automáticamente al fallar",
                 key="btn_powerup_segunda")
    
    st.markdown("---")
    
    # Temporizador si aplica
    if st.session_state.tiempo_limite:
        tiempo_actual = (datetime.now() - st.session_state.tiempo_inicio).total_seconds()
        tiempo_restante = max(0, st.session_state.tiempo_limite - tiempo_actual)
        
        if tiempo_restante > 0:
            color_timer = "🟢" if tiempo_restante > 10 else "🟡" if tiempo_restante > 5 else "🔴"
            st.markdown(f"## {color_timer} Tiempo restante: {int(tiempo_restante)}s")
            
            # Barra de progreso
            progreso = tiempo_restante / st.session_state.tiempo_limite
            st.progress(progreso)
        else:
            st.error("⏰ ¡Tiempo agotado!")
            st.session_state.vidas -= 1
            st.session_state.racha = 0
            if st.session_state.vidas > 0:
                generar_pregunta()
                st.rerun()
            else:
                st.session_state.modo = "fin_juego"
                st.rerun()
    
    # Mostrar pregunta
    if st.session_state.pregunta_actual:
        # Header responsive
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"### 📚 {st.session_state.categoria}")
            total_palabras = len(VOCABULARIO[st.session_state.categoria])
            palabras_vistas = len(st.session_state.preguntas_usadas)
            st.markdown(f"**Progreso: {palabras_vistas}/{total_palabras}**")
        
        with col2:
            if st.button("🔊", key="btn_escuchar_pregunta", help="Escuchar palabra", use_container_width=True):
                reproducir_audio(st.session_state.pregunta_actual['kichwa'], lang='es')
        
        # Mostrar la pregunta con estilo mejorado y responsive
        pregunta_html = f"""
        <div style="
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: clamp(1.5em, 4vw, 2.5em);
            border-radius: 20px;
            text-align: center;
            margin: 1em 0;
            box-shadow: 0 10px 25px rgba(0,0,0,0.3);
            border: 3px solid rgba(255,255,255,0.2);
        ">
            <h1 style="color: white; margin: 0; font-size: clamp(1.5em, 5vw, 3em); text-shadow: 2px 2px 4px rgba(0,0,0,0.3);">
                🎯 ¿Qué significa <strong style="color: #FFD700;">{st.session_state.pregunta_actual['kichwa']}</strong>?
            </h1>
        </div>
        """
        st.markdown(pregunta_html, unsafe_allow_html=True)
        
        # Mostrar modo de juego responsive
        st.markdown(f"<p style='text-align: center; color: #666; font-size: clamp(0.9em, 2.5vw, 1.1em);'>🎮 {st.session_state.modo_juego} | 🎯 {st.session_state.dificultad}</p>", unsafe_allow_html=True)
        
        st.markdown("### 👇 Selecciona la respuesta correcta:")
        
        # Mostrar opciones en grid dinámico y responsive
        num_opciones = len(st.session_state.opciones)
        
        # En móvil, siempre 1 columna. En desktop, 2 o más
        if num_opciones <= 4:
            cols = st.columns(1)  # Una columna en móvil
        elif num_opciones <= 6:
            cols = st.columns(2)  # Dos columnas
        else:
            cols = st.columns(2)  # Dos columnas incluso con muchas opciones
        
        for idx, opcion in enumerate(st.session_state.opciones):
            col_idx = idx % len(cols)
            with cols[col_idx]:
                if st.button(
                    f"{opcion['castellano']}", 
                    key=f"opcion_{idx}_{opcion['kichwa']}",
                    use_container_width=True,
                    disabled=st.session_state.respuesta_bloqueada
                ):
                    verificar_respuesta(opcion)
                    st.rerun()
    
    # Mostrar pista mejorada
    if st.session_state.racha == 0 and st.session_state.preguntas_contestadas > 0:
        with st.expander("💡 ¿Necesitas ayuda?"):
            col1, col2 = st.columns(2)
            with col1:
                st.info(f"📚 Categoría: **{st.session_state.categoria}**")
            with col2:
                if st.button("🔊 Escuchar de nuevo", key="btn_pista_audio"):
                    reproducir_audio(st.session_state.pregunta_actual['kichwa'], lang='es')
    
    # Mostrar progreso de palabras únicas
    total_palabras_categoria = len(VOCABULARIO[st.session_state.categoria])
    palabras_completadas = min(len(st.session_state.preguntas_usadas), total_palabras_categoria)
    progreso_porcentaje = (palabras_completadas / total_palabras_categoria) * 100
    
    st.markdown("---")
    st.markdown(f"### 📈 Palabras únicas vistas: {palabras_completadas}/{total_palabras_categoria} ({progreso_porcentaje:.0f}%)")
    st.progress(progreso_porcentaje / 100)
    
    st.markdown("---")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("🏠 Volver al menú", key="volver_menu_juego"):
            st.session_state.modo = "menu"
            st.rerun()
    with col2:
        if st.button("🔄 Nueva partida", key="nueva_partida_juego"):
            reiniciar_juego()
            st.rerun()
    
    # Panel de logros
    if st.session_state.logros:
        with st.expander(f"🏆 Logros Desbloqueados ({len(st.session_state.logros)})"):
            for logro in st.session_state.logros:
                st.success(f"⭐ {logro}")

# FIN DEL JUEGO
elif st.session_state.modo == "fin_juego":
    st.markdown('<h1 class="main-title">🎮 ¡Juego Terminado!</h1>', unsafe_allow_html=True)
    
    # Calcular calificación mejorada
    puntos = st.session_state.puntos
    if puntos >= 1000:
        calificacion = "👑 ¡LEYENDA KICHWA!"
        mensaje = "¡Eres un verdadero maestro! Tu dominio es extraordinario."
        color = "#FFD700"
    elif puntos >= 500:
        calificacion = "⭐⭐⭐⭐⭐ ¡EXCELENTE!"
        mensaje = "¡Increíble! Demuestras un gran conocimiento del Kichwa."
        color = "#FF6B6B"
    elif puntos >= 300:
        calificacion = "⭐⭐⭐⭐ ¡MUY BIEN!"
        mensaje = "¡Sigue así! Vas por muy buen camino."
        color = "#4ECDC4"
    elif puntos >= 150:
        calificacion = "⭐⭐⭐ ¡BIEN!"
        mensaje = "¡Buen trabajo! Sigue practicando."
        color = "#95E1D3"
    elif puntos >= 50:
        calificacion = "⭐⭐ ¡REGULAR!"
        mensaje = "Puedes mejorar. ¡No te rindas!"
        color = "#FFA07A"
    else:
        calificacion = "⭐ ¡SIGUE INTENTANDO!"
        mensaje = "La práctica hace al maestro. ¡Tú puedes!"
        color = "#DDA0DD"
    
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, {color} 0%, {color}88 100%);
        padding: 2em;
        border-radius: 20px;
        text-align: center;
        margin: 1em 0;
        box-shadow: 0 10px 25px rgba(0,0,0,0.3);
    ">
        <h2 style="color: white; font-size: 2.5em; margin: 0;">{calificacion}</h2>
        <p style="color: white; font-size: 1.3em; margin-top: 0.5em;">{mensaje}</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Estadísticas detalladas
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("💎 Puntos Totales", st.session_state.puntos)
    with col2:
        st.metric("✅ Preguntas Correctas", st.session_state.preguntas_contestadas)
    with col3:
        st.metric("🔥 Mejor Racha", st.session_state.mejor_racha)
    with col4:
        nivel, _ = calcular_nivel()
        st.metric("⭐ Nivel Alcanzado", nivel)
    
    # Segunda fila de estadísticas - añadir palabras únicas
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        if st.session_state.tiempo_respuesta:
            tiempo_promedio = sum(st.session_state.tiempo_respuesta) / len(st.session_state.tiempo_respuesta)
            st.metric("⏱️ Tiempo Promedio", f"{tiempo_promedio:.1f}s")
    
    with col2:
        if st.session_state.tiempo_respuesta:
            tiempo_mejor = min(st.session_state.tiempo_respuesta)
            st.metric("⚡ Mejor Tiempo", f"{tiempo_mejor:.1f}s")
    
    with col3:
        correctas = sum(1 for h in st.session_state.historial if h.get('correcta', False))
        total = len(st.session_state.historial)
        precision = (correctas / total * 100) if total > 0 else 0
        st.metric("🎯 Precisión", f"{precision:.1f}%")
    
    with col4:
        xp_total = sum(h.get('xp', 0) for h in st.session_state.historial if h.get('correcta', False))
        st.metric("💫 XP Ganado", xp_total)
    
    with col5:
        total_palabras_cat = len(VOCABULARIO.get(st.session_state.categoria, []))
        palabras_unicas = min(len([h for h in st.session_state.historial if h.get('correcta', False)]), total_palabras_cat)
        st.metric("📚 Palabras Únicas", f"{palabras_unicas}/{total_palabras_cat}")
    
    st.markdown("---")
    
    # Logros desbloqueados
    if st.session_state.logros:
        st.markdown("### 🏆 Logros Desbloqueados en esta Partida")
        cols = st.columns(min(3, len(st.session_state.logros)))
        for idx, logro in enumerate(st.session_state.logros):
            with cols[idx % 3]:
                st.success(f"⭐ {logro}")
    
    st.markdown("---")
    
    # Análisis de rendimiento
    with st.expander("📊 Análisis Detallado de Rendimiento"):
        if st.session_state.historial:
            st.markdown("#### Últimas 10 Respuestas:")
            for i, item in enumerate(reversed(st.session_state.historial[-10:]), 1):
                if item.get('correcta', False):
                    st.success(f"✅ {item['pregunta']} - ⚡ {item.get('tiempo', 0):.1f}s - 💎 {item.get('puntos', 0)} pts - 💫 {item.get('xp', 0)} XP")
                else:
                    st.error(f"❌ {item['pregunta']} - Correcta: {item.get('respuesta_correcta', 'N/A')} - ⏱️ {item.get('tiempo', 0):.1f}s")
        
        # Gráfico de progreso
        if st.session_state.tiempo_respuesta:
            st.markdown("#### 📈 Evolución de Tiempos de Respuesta")
            import matplotlib.pyplot as plt
            
            fig, ax = plt.subplots(figsize=(10, 4))
            ax.plot(st.session_state.tiempo_respuesta, marker='o', linestyle='-', color='#667eea')
            ax.axhline(y=sum(st.session_state.tiempo_respuesta)/len(st.session_state.tiempo_respuesta), 
                      color='r', linestyle='--', label='Promedio')
            ax.set_xlabel('Número de Pregunta')
            ax.set_ylabel('Tiempo (segundos)')
            ax.set_title('Tiempos de Respuesta a lo Largo del Juego')
            ax.legend()
            ax.grid(True, alpha=0.3)
            st.pyplot(fig)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 Jugar de nuevo", use_container_width=True, type="primary", key="jugar_nuevo_fin"):
            st.session_state.modo = "seleccionar_categoria"
            st.rerun()
    with col2:
        if st.button("🏠 Volver al menú", use_container_width=True, key="volver_menu_fin"):
            st.session_state.modo = "menu"
            st.rerun()

# DICCIONARIO
elif st.session_state.modo == "diccionario":
    st.markdown('<h1 class="main-title">📚 Diccionario Kichwa</h1>', unsafe_allow_html=True)
    
    if st.button("⬅️ Volver al menú", key="volver_menu_dict"):
        st.session_state.modo = "menu"
        st.rerun()
    
    st.markdown("---")
    
    # Layout responsive
    categoria_dict = st.selectbox("Selecciona una categoría:", list(VOCABULARIO.keys()))
    
    buscar = st.text_input("🔍 Buscar palabra:", "")
    
    datos = VOCABULARIO[categoria_dict]
    
    if buscar:
        datos = [item for item in datos if 
                 buscar.lower() in item['kichwa'].lower() or 
                 buscar.lower() in item['castellano'].lower()]
    
    st.markdown(f"### Total de palabras encontradas: {len(datos)}")
    st.markdown("---")
    
    # Mostrar en formato más compacto para móvil
    for idx, item in enumerate(datos, 1):
        with st.container():
            col1, col2, col3 = st.columns([1, 5, 1])
            
            with col1:
                st.markdown(f"**#{idx}**")
            
            with col2:
                st.markdown(f"### 🗣️ {item['kichwa']}")
                
                # Si es color, mostrar el color
                if categoria_dict == "Colores" and 'color' in item:
                    color_hex = item['color']
                    border = "1px solid #000" if color_hex == "#FFFFFF" else "none"
                    st.markdown(f"""
                    <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
                        <div style="
                            width: 30px;
                            height: 30px;
                            background-color: {color_hex};
                            border: {border};
                            border-radius: 5px;
                            flex-shrink: 0;
                        "></div>
                        <span style="font-size: clamp(1em, 3vw, 1.2em);"><strong>{item['castellano']}</strong></span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"### 📝 {item['castellano']}")
            
            with col3:
                if st.button("🔊", key=f"audio_dict_{idx}_{item['kichwa']}", help="Escuchar", use_container_width=True):
                    reproducir_audio(item['kichwa'], lang='es')
            
            if idx < len(datos):
                st.markdown("---")

# ESTADÍSTICAS
elif st.session_state.modo == "estadisticas":
    st.markdown('<h1 class="main-title">📊 Estadísticas</h1>', unsafe_allow_html=True)
    
    if st.button("⬅️ Volver al menú", key="volver_menu_stats"):
        st.session_state.modo = "menu"
        st.rerun()
    
    st.markdown("---")
    
    # Grid responsive
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("🏆 Mejor Racha Histórica", st.session_state.mejor_racha)
        st.metric("💎 Puntos Actuales", st.session_state.puntos)
    
    with col2:
        total_palabras = sum(len(v) for v in VOCABULARIO.values())
        st.metric("📚 Total de Palabras Disponibles", total_palabras)
        st.metric("✅ Preguntas Respondidas (Sesión)", st.session_state.preguntas_contestadas)
    
    st.markdown("---")
    st.markdown("### 📖 Vocabulario por Categoría")
    
    for categoria, palabras in VOCABULARIO.items():
        st.markdown(f"**{categoria}:** {len(palabras)} palabras")
    
    st.markdown("---")
    
    # Información adicional
    st.markdown("### 📚 Recursos Recomendados")
    st.info("""
    **Para profundizar en el Kichwa:**
    
    
    📖 **Libros:**
    - "Shimiyuk Kamu - Diccionario Kichwa-Castellano"
    - "Yachakukkunapa Shimiyuk Kamu"
    
    """)
