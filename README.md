# Recordatorios
"Aplicación web de gestión de tareas y recordatorios interactivos, desarrollada en Python con Streamlit y optimizada para una organización eficiente del tiempo."

**VocalReminder** es un asistente personal de gestión de tareas y recordatorios interactivos optimizado para dispositivos móviles. La aplicación combina una interfaz web moderna en formato de tarjetas con reproducción de texto a voz automatizada.

## 🚀 Características principales
* ✍️ **Programar Alerta:** Registra eventos con descripción, fecha y hora mediante un formulario limpio y responsivo.
* 📋 **Tu Agenda Activa:** Visualiza tus pendientes en un panel interactivo con tarjetas de diseño premium.
* 📢 **Motor de Voz Inteligente:** Escucha confirmaciones inmediatas al agendar un evento o reproduce tu agenda completa del día mediante voz artificial nativa.
* 💾 **Persistencia de datos:** Guarda tus alertas de forma automática en una base de datos local (`fechas_recordatorios.csv`).

## 🛠️ Tecnologías utilizadas
* **Python** (Lógica principal del servidor)
* **Streamlit** (Diseño de la interfaz web móvil y pestañas)
* **Pandas** (Estructuración, lectura y actualización de la base de datos de alertas)
* **JavaScript Nativo** (Uso de la API de síntesis de voz `SpeechSynthesisUtterance` del navegador)