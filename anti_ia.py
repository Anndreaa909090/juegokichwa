import streamlit as st
import random
from datetime import datetime
import base64
from gtts import gTTS
import os
import tempfile


st.set_page_config(
    page_title="KichwaPlay - Aprende Jugando",
    page_icon="🎮",
    layout="wide"
)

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
if 'historial' not in st.session_state:
    st.session_state.historial = []

def calcular_nivel():
    nivel = int(st.session_state.xp / 100) + 1
    xp_para_siguiente = (nivel * 100) - st.session_state.xp
    return nivel, xp_para_siguiente

def desbloquear_logro(nombre_logro, descripcion):
    if nombre_logro not in st.session_state.logros:
        st.session_state.logros.append(nombre_logro)
        st.balloons()
        st.success(f"🏆 ¡Logro desbloqueado! {nombre_logro}: {descripcion}")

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

def generar_pregunta():
    datos = VOCABULARIO[st.session_state.categoria]
    
    preguntas_disponibles = [item for item in datos 
                            if item['kichwa'] not in st.session_state.preguntas_usadas]
    
    if not preguntas_disponibles:
        st.session_state.todas_preguntas_agotadas = True
        st.session_state.preguntas_usadas = []
        preguntas_disponibles = datos
        st.info("🎉 ¡Has completado todas las palabras! Comenzando nuevo ciclo...")
    else:
        st.session_state.todas_preguntas_agotadas = False
    
    correcta = random.choice(preguntas_disponibles)
    st.session_state.preguntas_usadas.append(correcta['kichwa'])
    
    if st.session_state.modo_juego == "Desafío Extremo":
        num_opciones = 8
    elif st.session_state.dificultad == "Difícil":
        num_opciones = 6
    elif st.session_state.dificultad == "Normal":
        num_opciones = 4
    else:
        num_opciones = 3
    
    incorrectas = [item for item in datos if item['kichwa'] != correcta['kichwa']]
    num_opciones_incorrectas = min(num_opciones - 1, len(incorrectas))
    opciones_incorrectas = random.sample(incorrectas, num_opciones_incorrectas)
    
    todas_opciones = opciones_incorrectas + [correcta]
    random.shuffle(todas_opciones)
    
    st.session_state.pregunta_actual = correcta
    st.session_state.opciones = todas_opciones
    st.session_state.tiempo_inicio = datetime.now()
    st.session_state.respuesta_bloqueada = False
    
    if st.session_state.modo_juego == "Contrarreloj":
        st.session_state.tiempo_limite = 15
    elif st.session_state.modo_juego == "Desafío Extremo":
        st.session_state.tiempo_limite = 10
    else:
        st.session_state.tiempo_limite = None

def verificar_respuesta(seleccionada):
    if st.session_state.respuesta_bloqueada:
        return
    
    st.session_state.respuesta_bloqueada = True
    tiempo_transcurrido = (datetime.now() - st.session_state.tiempo_inicio).total_seconds()
    st.session_state.tiempo_respuesta.append(tiempo_transcurrido)
    
    if seleccionada['kichwa'] == st.session_state.pregunta_actual['kichwa']:
        puntos_base = 10
        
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
        
        if st.session_state.racha >= 10:
            st.session_state.combo_multiplier = 3.0
            combo_msg = "🔥 COMBO x3!"
        elif st.session_state.racha >= 5:
            st.session_state.combo_multiplier = 2.0
            combo_msg = "🔥 COMBO x2!"
        else:
            st.session_state.combo_multiplier = 1.0
            combo_msg = ""
        
        if st.session_state.dificultad == "Difícil":
            bonus_dificultad = 5
        elif st.session_state.modo_juego == "Desafío Extremo":
            bonus_dificultad = 10
        else:
            bonus_dificultad = 0
        
        puntos_sin_multiplicar = puntos_base + bonus_velocidad + bonus_dificultad
        puntos_ganados = int(puntos_sin_multiplicar * st.session_state.combo_multiplier)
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
        
        total_palabras = len(VOCABULARIO[st.session_state.categoria])
        if len(st.session_state.preguntas_usadas) >= total_palabras and not st.session_state.todas_preguntas_agotadas:
            desbloquear_logro(f"Dominio de {st.session_state.categoria}", 
                            f"Completaste todas las {total_palabras} palabras de {st.session_state.categoria}")
        
        mensaje_principal = f"✅ ¡CORRECTO! +{puntos_ganados} pts | +{xp_ganado} XP"
        mensaje_detalles = f"{velocidad_msg} {combo_msg}".strip()
        
        st.success(f"{mensaje_principal}\n{mensaje_detalles}")
        
        if random.random() < 0.1:
            power_up = random.choice(['eliminar_2', 'tiempo_extra', 'segunda_oportunidad'])
            st.session_state.power_ups[power_up] += 1
            st.info(f"🎁 ¡Power-up obtenido! {power_up.replace('_', ' ').title()}")
        
        import time
        time.sleep(0.5)
        generar_pregunta()
        
    else:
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
                import time
                time.sleep(0.5)
                generar_pregunta()
            else:
                st.session_state.modo = "fin_juego"

def reiniciar_juego():
    st.session_state.puntos = 0
    st.session_state.vidas = 3
    st.session_state.preguntas_contestadas = 0
    st.session_state.racha = 0
    st.session_state.combo_multiplier = 1.0
    st.session_state.historial = []
    st.session_state.tiempo_respuesta = []
    st.session_state.preguntas_usadas = []
    st.session_state.todas_preguntas_agotadas = False
    generar_pregunta()

def usar_power_up_eliminar():
    if st.session_state.power_ups['eliminar_2'] > 0 and len(st.session_state.opciones) > 2:
        st.session_state.power_ups['eliminar_2'] -= 1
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

# CSS personalizado - CORREGIDO para mejor contraste
st.markdown("""
<style>
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #4facfe 75%, #00f2fe 100%);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    [data-testid="stAppViewContainer"]::before {
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(255, 255, 255, 0.85);
        z-index: 0;
        pointer-events: none;
    }
    
    [data-testid="stAppViewContainer"] > div {
        position: relative;
        z-index: 1;
    }
    
    .main-title {
        text-align: center;
        font-size: clamp(2em, 8vw, 3.5em);
        font-weight: bold;
        color: #5a4fcf;
        margin-bottom: 0.2em;
        padding: 0 0.5em;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    .subtitle {
        text-align: center;
        font-size: clamp(1em, 4vw, 1.3em);
        color: #2c3e50;
        margin-bottom: 1.5em;
        padding: 0 1em;
        font-weight: 500;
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
        background: white;
        border: 2px solid #667eea;
        color: #667eea; 
    }
    
    .stButton>button:hover {
        background: #667eea;
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    
    .stImage > img {
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        border: 4px solid white;
    }
    
    /* CORRECCIÓN CRÍTICA: Forzar color oscuro en expanders */
    div[data-testid="stExpander"] {
        background: rgba(255, 255, 255, 0.95) !important;
        border-radius: 10px;
        border: 1px solid rgba(102, 126, 234, 0.2);
    }
    
    div[data-testid="stExpander"] p,
    div[data-testid="stExpander"] li,
    div[data-testid="stExpander"] span,
    div[data-testid="stExpander"] div,
    div[data-testid="stExpander"] label {
        color: #2c3e50 !important;
    }
    
    div[data-testid="stExpander"] strong {
        color: #1a252f !important;
    }
    
    div[data-testid="stExpander"] h1,
    div[data-testid="stExpander"] h2,
    div[data-testid="stExpander"] h3,
    div[data-testid="stExpander"] h4 {
        color: #5a4fcf !important;
    }
    
    /* Asegurar que alerts sean visibles */
    .stAlert p, .stAlert li, .stAlert span, .stAlert div {
        color: #2c3e50 !important;
    }
    
    /* CRÍTICO: Forzar todos los h1, h2, h3 a ser oscuros */
    h1, h2, h3, h4, h5, h6 {
        color: #2c3e50 !important;
    }
    
    /* Forzar markdown de streamlit a ser oscuro */
    .stMarkdown p, .stMarkdown span, .stMarkdown div {
        color: #2c3e50 !important;
    }
    
    /* Títulos específicos en el área principal */
    [data-testid="stMarkdownContainer"] h1,
    [data-testid="stMarkdownContainer"] h2,
    [data-testid="stMarkdownContainer"] h3,
    [data-testid="stMarkdownContainer"] h4 {
        color: #2c3e50 !important;
    }
    
    [data-testid="stMarkdownContainer"] p {
        color: #2c3e50 !important;
    }
    
    /* Asegurar que strong/bold también sea oscuro */
    strong, b {
        color: #1a252f !important;
    }
    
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
        [data-testid="column"] {
            min-width: 0 !important;
        }
    }
    
    @media (max-width: 768px) {
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
    }
</style>
""", unsafe_allow_html=True)

if st.session_state.modo == "menu":
    st.markdown('<h1 class="main-title">🌟 RUNASHIMI</h1>', unsafe_allow_html=True)
    
    # MANEJO MEJORADO DE LA IMAGEN con debugging
    imagen_cargada = False
    try:
        # Intenta varias rutas posibles
        rutas_posibles = ['kichwa.png', './kichwa.png', 'Kichwa.png', './Kichwa.png']
        
        for ruta in rutas_posibles:
            if os.path.exists(ruta):
                col1, col2, col3 = st.columns([0.5, 3, 0.5])
                with col2:
                    st.image(ruta, use_column_width=True)
                imagen_cargada = True
                break
        
        if not imagen_cargada:
            # Debug: Mostrar archivos en el directorio actual
            archivos = os.listdir('.')
            archivos_img = [f for f in archivos if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            
            if archivos_img:
                st.info(f"📸 Imagen 'kichwa.png' no encontrada. Imágenes disponibles: {', '.join(archivos_img)}")
            else:
                st.info("📸 No se encontró la imagen 'kichwa.png' en el directorio. Asegúrate de subirla junto con el archivo .py")
    
    except Exception as e:
        st.warning(f"⚠️ Error al cargar la imagen: {str(e)}")
    
    st.markdown('<p class="subtitle">Aprende Kichwa de manera interactiva y divertida 🎯</p>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown('<h3 style="color: #2c3e50 !important;">🎮 Modos de Juego</h3>', unsafe_allow_html=True)
    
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
    
    with st.expander("📖 ¿Cómo funciona?", expanded=False):
        st.markdown("""
        **RunaShimi** es tu plataforma interactiva para aprender Kichwa 🌟
        
        **🎯 Cómo jugar:**
        1. Elige una categoría que te guste
        2. Escucha y lee la palabra en Kichwa
        3. Selecciona la traducción correcta
        4. ¡Acumula puntos, rachas y power-ups!
        
        **💎 Sistema de recompensas:**
        - ⚡ Responde rápido para bonus de velocidad
        - 🔥 Mantén rachas para multiplicadores x2 y x3
        - 🎁 Gana power-ups aleatorios
        - ⭐ Sube de nivel con experiencia (XP)
        - 🏆 Desbloquea logros especiales
        
        **🎮 Modos de juego:**
        - Clásico: Aprende sin presión
        - Contrarreloj: Pon a prueba tu velocidad
        - Desafío Extremo: Para expertos
        """)
    
    st.markdown("---")
    
    with st.expander("📚 Acerca del Proyecto"):
        st.markdown("""
        ### 🎓 Instituto Universitario Tecnológico del Azuay
        
        **Proyecto Educativo de Aprendizaje de Kichwa**
        
        ---
        
        **Desarrollado por:**  
        **Mariuxi Andrea Calle Dumaguala**
        
        ---
        
        Este proyecto busca preservar y promover la lengua Kichwa mediante 
        una plataforma interactiva de aprendizaje que utiliza técnicas de 
        gamificación para hacer el proceso educativo más atractivo y efectivo.
        
        **Objetivos del proyecto:**
        - Facilitar el aprendizaje del Kichwa de manera lúdica
        - Preservar la lengua ancestral
        - Promover la identidad cultural ecuatoriana
        - Hacer accesible el aprendizaje a todas las edades
        """)
    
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
        
        st.markdown(f"""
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
        
        st.markdown(f"""
        **{modo_juego}:**
        - Clásico: Sin límite de tiempo
        - Contrarreloj: 15s por pregunta
        - Desafío Extremo: 10s + 8 opciones!
        """)

# SELECCIÓN DE CATEGORÍA
elif st.session_state.modo == "seleccionar_categoria":
    st.markdown('<h1 class="main-title">🎯 Elige tu Aventura</h1>', unsafe_allow_html=True)
    
    if st.button("⬅️ Volver al menú", key="volver_menu_cat"):
        st.session_state.modo = "menu"
        st.rerun()
    
    st.markdown("---")
    
    categorias = [
        ("🎨 COLORES", "Colores", "15 palabras"),
        ("🐾 ANIMALES", "Animales", "32 palabras"),
        ("👕 VESTIMENTA", "Vestimenta", "16 palabras"),
        ("🔢 NÚMEROS", "Números", "17 palabras")
    ]
    
    for emoji_titulo, cat_key, num_palabras in categorias:
        if st.button(f"{emoji_titulo}\n{num_palabras}", use_container_width=True, key=f"btn_cat_{cat_key}"):
            st.session_state.categoria = cat_key
            st.session_state.modo = "juego"
            reiniciar_juego()
            st.rerun()

# [El resto del código permanece igual - modo juego, fin_juego, diccionario y estadisticas]
# Por brevedad, incluiré solo las secciones restantes resumidas

elif st.session_state.modo == "juego":
    nivel_actual, xp_necesario = calcular_nivel()
    st.session_state.nivel = nivel_actual
    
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
    
    st.markdown("---")
    st.markdown('<h3 style="color: #2c3e50 !important;">🎁 Power-Ups Disponibles</h3>', unsafe_allow_html=True)
    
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
    
    if st.session_state.tiempo_limite:
        tiempo_actual = (datetime.now() - st.session_state.tiempo_inicio).total_seconds()
        tiempo_restante = max(0, st.session_state.tiempo_limite - tiempo_actual)
        
        if tiempo_restante > 0:
            color_timer = "🟢" if tiempo_restante > 10 else "🟡" if tiempo_restante > 5 else "🔴"
            st.markdown(f"## {color_timer} Tiempo restante: {int(tiempo_restante)}s")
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
    
    if st.session_state.pregunta_actual:
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f'<h3 style="color: #2c3e50 !important;">📚 {st.session_state.categoria}</h3>', unsafe_allow_html=True)
            total_palabras = len(VOCABULARIO[st.session_state.categoria])
            palabras_vistas = len(st.session_state.preguntas_usadas)
            st.markdown(f"**Progreso: {palabras_vistas}/{total_palabras}**")
        
        with col2:
            if st.button("🔊", key="btn_escuchar_pregunta", help="Escuchar palabra", use_container_width=True):
                reproducir_audio(st.session_state.pregunta_actual['kichwa'], lang='es')
        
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
        
        st.markdown(f"<p style='text-align: center; color: #2c3e50; font-size: clamp(0.9em, 2.5vw, 1.1em);'>🎮 {st.session_state.modo_juego} | 🎯 {st.session_state.dificultad}</p>", unsafe_allow_html=True)
        
        st.markdown('<h3 style="color: #2c3e50 !important;">👇 Selecciona la respuesta correcta:</h3>', unsafe_allow_html=True)
        
        num_opciones = len(st.session_state.opciones)
        cols = st.columns(2 if num_opciones > 4 else 1)
        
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
    
    if st.session_state.racha == 0 and st.session_state.preguntas_contestadas > 0:
        with st.expander("💡 ¿Necesitas ayuda?"):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"📚 Categoría: **{st.session_state.categoria}**")
            with col2:
                if st.button("🔊 Escuchar de nuevo", key="btn_pista_audio"):
                    reproducir_audio(st.session_state.pregunta_actual['kichwa'], lang='es')
    
    total_palabras_categoria = len(VOCABULARIO[st.session_state.categoria])
    palabras_completadas = min(len(st.session_state.preguntas_usadas), total_palabras_categoria)
    progreso_porcentaje = (palabras_completadas / total_palabras_categoria) * 100
    
    st.markdown("---")
    st.markdown(f'<h3 style="color: #2c3e50 !important;">📈 Palabras únicas vistas: {palabras_completadas}/{total_palabras_categoria} ({progreso_porcentaje:.0f}%)</h3>', unsafe_allow_html=True)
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
    
    if st.session_state.logros:
        with st.expander(f"🏆 Logros Desbloqueados ({len(st.session_state.logros)})"):
            for logro in st.session_state.logros:
                st.success(f"⭐ {logro}")

elif st.session_state.modo == "fin_juego":
    st.markdown('<h1 class="main-title">🎮 ¡Juego Terminado!</h1>', unsafe_allow_html=True)
    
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
    
    if st.session_state.logros:
        st.markdown('<h3 style="color: #2c3e50 !important;">🏆 Logros Desbloqueados en esta Partida</h3>', unsafe_allow_html=True)
        cols = st.columns(min(3, len(st.session_state.logros)))
        for idx, logro in enumerate(st.session_state.logros):
            with cols[idx % 3]:
                st.success(f"⭐ {logro}")
    
    st.markdown("---")
    
    with st.expander("📊 Análisis Detallado de Rendimiento"):
        if st.session_state.historial:
            st.markdown('<h4 style="color: #2c3e50 !important;">Últimas 10 Respuestas:</h4>', unsafe_allow_html=True)
            for i, item in enumerate(reversed(st.session_state.historial[-10:]), 1):
                if item.get('correcta', False):
                    st.success(f"✅ {item['pregunta']} - ⚡ {item.get('tiempo', 0):.1f}s - 💎 {item.get('puntos', 0)} pts - 💫 {item.get('xp', 0)} XP")
                else:
                    st.error(f"❌ {item['pregunta']} - Correcta: {item.get('respuesta_correcta', 'N/A')} - ⏱️ {item.get('tiempo', 0):.1f}s")
        
        if st.session_state.tiempo_respuesta:
            st.markdown('<h4 style="color: #2c3e50 !important;">📈 Evolución de Tiempos de Respuesta</h4>', unsafe_allow_html=True)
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

elif st.session_state.modo == "diccionario":
    st.markdown('<h1 class="main-title">📚 Diccionario Kichwa</h1>', unsafe_allow_html=True)
    
    if st.button("⬅️ Volver al menú", key="volver_menu_dict"):
        st.session_state.modo = "menu"
        st.rerun()
    
    st.markdown("---")
    
    categoria_dict = st.selectbox("Selecciona una categoría:", list(VOCABULARIO.keys()))
    buscar = st.text_input("🔍 Buscar palabra:", "")
    
    datos = VOCABULARIO[categoria_dict]
    
    if buscar:
        datos = [item for item in datos if 
                 buscar.lower() in item['kichwa'].lower() or 
                 buscar.lower() in item['castellano'].lower()]
    
    st.markdown(f'<h3 style="color: #2c3e50 !important;">Total de palabras encontradas: {len(datos)}</h3>', unsafe_allow_html=True)
    st.markdown("---")
    
    for idx, item in enumerate(datos, 1):
        with st.container():
            col1, col2, col3 = st.columns([1, 5, 1])
            
            with col1:
                st.markdown(f"**#{idx}**")
            
            with col2:
                st.markdown(f'<h3 style="color: #2c3e50 !important;">🗣️ {item["kichwa"]}</h3>', unsafe_allow_html=True)
                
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
                        <span style="font-size: clamp(1em, 3vw, 1.2em); color: #2c3e50;"><strong>{item['castellano']}</strong></span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f'<h3 style="color: #2c3e50 !important;">📝 {item["castellano"]}</h3>', unsafe_allow_html=True)
            
            with col3:
                if st.button("🔊", key=f"audio_dict_{idx}_{item['kichwa']}", help="Escuchar", use_container_width=True):
                    reproducir_audio(item['kichwa'], lang='es')
            
            if idx < len(datos):
                st.markdown("---")

elif st.session_state.modo == "estadisticas":
    st.markdown('<h1 class="main-title">📊 Estadísticas</h1>', unsafe_allow_html=True)
    
    if st.button("⬅️ Volver al menú", key="volver_menu_stats"):
        st.session_state.modo = "menu"
        st.rerun()
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("🏆 Mejor Racha Histórica", st.session_state.mejor_racha)
        st.metric("💎 Puntos Actuales", st.session_state.puntos)
    
    with col2:
        total_palabras = sum(len(v) for v in VOCABULARIO.values())
        st.metric("📚 Total de Palabras Disponibles", total_palabras)
        st.metric("✅ Preguntas Respondidas (Sesión)", st.session_state.preguntas_contestadas)
    
    st.markdown("---")
    st.markdown('<h3 style="color: #2c3e50 !important;">📖 Vocabulario por Categoría</h3>', unsafe_allow_html=True)
    
    for categoria, palabras in VOCABULARIO.items():
        st.markdown(f"**{categoria}:** {len(palabras)} palabras")
    
    st.markdown("---")
    
    st.markdown('<h3 style="color: #2c3e50 !important;">🎓 Información del Proyecto</h3>', unsafe_allow_html=True)
    st.info("""
    **Instituto Universitario Tecnológico del Azuay**
    
    Proyecto Educativo de Aprendizaje de Kichwa
    
    **Desarrollado por:** Mariuxi Andrea Calle Dumaguala
    
    Este proyecto tiene como objetivo promover y preservar la lengua Kichwa 
    mediante una plataforma interactiva de aprendizaje.
    """)
