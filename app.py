import streamlit as st
import pandas as pd
from datetime import datetime
import os

# 1. Configuración de página con diseño optimizado para móvil
st.set_page_config(page_title="🗣️ Asistente de Voz", page_icon="🔔", layout="centered")

# 2. Diseño Interactivo y Atractivo (CSS Personalizado)
st.markdown("""
    <style>
    /* Estilizar el título principal */
    .main-title {
        font-size: 32px !important;
        font-weight: 800;
        color: #FF4B4B;
        text-align: center;
        margin-bottom: 5px;
    }
    .subtitle {
        font-size: 16px;
        color: #A3A3A3;
        text-align: center;
        margin-bottom: 25px;
    }
    /* Tarjetas contenedoras para los recordatorios */
    .card {
        background-color: #1E222B;
        padding: 18px;
        border-radius: 12px;
        border-left: 5px solid #FF4B4B;
        margin-bottom: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .card-title {
        font-size: 18px;
        font-weight: bold;
        color: #FFFFFF;
        margin-bottom: 5px;
    }
    .card-date {
        font-size: 14px;
        color: #00D1B2;
    }
    </style>
""", unsafe_allow_html=True)

# Base de datos local
DB_FILE = "fechas_recordatorios.csv"
if not os.path.exists(DB_FILE):
    pd.DataFrame(columns=["Evento", "Fecha", "Hora"]).to_csv(DB_FILE, index=False)

df_eventos = pd.read_csv(DB_FILE)

# Motor de voz optimizado (JavaScript nativo)
def hablar_texto(texto):
    js_code = f"""
    <script>
    var msg = new SpeechSynthesisUtterance("{texto}");
    msg.lang = "es-ES";
    msg.rate = 1.0; 
    window.speechSynthesis.speak(msg);
    </script>
    """
    st.components.v1.html(js_code, height=0)

# --- CABECERA VISUAL ---
st.markdown('<p class="main-title">✨ VocalReminder</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Tu asistente personal por voz optimizado para dispositivos móviles</p>', unsafe_allow_html=True)

# Menú moderno de pestañas superiores con iconos
tab1, tab2 = st.tabs(["✍️ Programar Alerta", "📋 Tu Agenda Activa"])

with tab1:
    st.markdown("### 🗓️ Crear Nuevo Recordatorio")
    
    # Formulario estético agrupado
    with st.container():
        nombre_evento = st.text_input("¿Qué evento deseas agendar?", placeholder="Ej. Tomar la medicación de la tarde")
        
        col1, col2 = st.columns(2)
        with col1:
            fecha_evento = st.date_input("Fecha", min_value=datetime.today())
        with col2:
            hora_evento = st.time_input("Hora")
            
        st.write("")
        if st.button("🚀 Guardar y Activar Voz", use_container_width=True):
            if nombre_evento.strip() == "":
                st.error("⚠️ Por favor, introduce una descripción válida para tu recordatorio.")
            else:
                nueva_fila = pd.DataFrame([{"Evento": nombre_evento, "Fecha": str(fecha_evento), "Hora": str(hora_evento)[:5]}])
                df_eventos = pd.concat([df_eventos, nueva_fila], ignore_index=True)
                df_eventos.to_csv(DB_FILE, index=False)
                
                # Configurar aviso inteligente por voz
                texto_confirmacion = f"Recordatorio programado. {nombre_evento}."
                st.success(f"🎯 ¡Agendado correctamente!")
                hablar_texto(texto_confirmacion)
                st.rerun()

with tab2:
    st.markdown("### ⏰ Próximos Eventos")
    
    if df_eventos.empty:
        st.info("No tienes alertas configuradas en este momento. ¡Añade tu primera fecha!")
    else:
        # En lugar de una tabla gris, iteramos el archivo para crear tarjetas web premium
        for _, fila in df_eventos.iterrows():
            # Intentar formatear la fecha para que sea más legible en español
            try:
                f_obj = datetime.strptime(fila['Fecha'], "%Y-%m-%d")
                fecha_bonita = f_obj.strftime("%d de %B, %Y")
            except:
                fecha_bonita = fila['Fecha']
                
            # Renderizar la tarjeta CSS personalizada
            st.markdown(f"""
                <div class="card">
                    <div class="card-title">🔔 {fila['Evento']}</div>
                    <div class="card-date">📅 {fecha_bonita} — ⏰ {fila['Hora']} hs</div>
                </div>
            """, unsafe_allow_html=True)
            
        st.write("---")
        
        # Acciones interactivas en pantalla móvil
        if st.button("📢 Reproducir Agenda Completa por Voz", use_container_width=True):
            texto_completo = "Atención, esta es tu agenda del día. "
            for _, fila in df_eventos.iterrows():
                texto_completo += f"Tienes: {fila['Evento']}, a las {fila['Hora']}. "
            hablar_texto(texto_completo)
            
        if st.button("🗑️ Limpiar Historial de Alertas", type="secondary", use_container_width=True):
            pd.DataFrame(columns=["Evento", "Fecha", "Hora"]).to_csv(DB_FILE, index=False)
            st.rerun()