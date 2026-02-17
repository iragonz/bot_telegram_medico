# ✅ Checklist de Entrega - Asistente Médico Virtual

Este checklist te ayudará a verificar que todo está listo para la entrega.

## 📋 Antes de Entregar

### ✅ Fase 1: Configuración Básica (30 min)

- [ ] **Instalar dependencias del sistema**
  - [ ] Tesseract OCR instalado
  - [ ] Python 3.9+ instalado
  - [ ] ffmpeg instalado (opcional para audio)

- [ ] **Configurar entorno Python**
  - [ ] Crear entorno virtual (`python -m venv venv`)
  - [ ] Activar entorno virtual
  - [ ] Instalar dependencias (`pip install -r requirements.txt`)

- [ ] **Configurar variables de entorno**
  - [ ] Copiar `.env.example` a `.env`
  - [ ] Obtener y configurar `GEMINI_API_KEY`
  - [ ] Obtener y configurar `TELEGRAM_BOT_TOKEN`
  - [ ] (Opcional) Configurar credenciales de Dialogflow

- [ ] **Verificar instalación**
  - [ ] Ejecutar `python src/verify_setup.py`
  - [ ] Todas las verificaciones pasadas (al menos las básicas)

### ✅ Fase 2: Datos y Base de Conocimiento (20 min)

- [ ] **Preparar documentos**
  - [ ] Añadir al menos 3-5 documentos médicos en `documents/`
  - [ ] Pueden ser PDFs o imágenes
  - [ ] Verificar que hay `muestra_paracetamol.txt` incluido

- [ ] **Procesar documentos**
  - [ ] Ejecutar `python src/ocr_processor.py`
  - [ ] Verificar archivos en `processed_documents/`
  - [ ] Revisar `processing_summary.json`

- [ ] **Ingestar a base vectorial**
  - [ ] Ejecutar `python src/vector_db_ingestion.py`
  - [ ] Verificar que ChromaDB tiene documentos
  - [ ] Al menos 3+ chunks en la colección

### ✅ Fase 3: Testing del Sistema (30 min)

- [ ] **Probar RAG Pipeline**
  - [ ] Ejecutar `python src/rag_pipeline.py`
  - [ ] Verificar que genera respuestas
  - [ ] Verificar que recupera contexto de documentos

- [ ] **Probar servicios de voz**
  - [ ] Ejecutar `python src/voice_services.py`
  - [ ] Verificar TTS genera archivo de audio
  - [ ] (Opcional) Probar STT con archivo de audio

- [ ] **Probar Bot de Telegram**
  - [ ] Ejecutar `python src/telegram_bot.py`
  - [ ] Bot inicia sin errores
  - [ ] Probar `/start` en Telegram
  - [ ] Probar mensaje de texto
  - [ ] Probar nota de voz
  - [ ] Verificar respuestas correctas

### ✅ Fase 4: Dialogflow (Opcional - 1 hora)

Si decides usar Dialogflow ES:

- [ ] **Configurar Google Cloud**
  - [ ] Crear proyecto en Google Cloud
  - [ ] Habilitar Dialogflow API
  - [ ] Crear Service Account
  - [ ] Descargar credenciales JSON

- [ ] **Crear Agente Dialogflow**
  - [ ] Crear agente en Dialogflow Console
  - [ ] Configurar al menos 10 intenciones
  - [ ] Configurar entidades custom (medicamento, síntoma, situación)
  - [ ] Configurar entidades regex (email, teléfono, código postal)
  - [ ] Configurar contextos y follow-ups

- [ ] **Configurar Webhook**
  - [ ] Iniciar webhook server (`python src/webhook_server.py`)
  - [ ] Iniciar ngrok (`ngrok http 5000`)
  - [ ] Configurar URL en Dialogflow Fulfillment
  - [ ] Probar webhook desde Dialogflow Console

### ✅ Fase 5: Documentación (30 min)

- [ ] **Revisar documentación**
  - [ ] Leer `README.md` completo
  - [ ] Revisar `INFORME_PROYECTO.md`
  - [ ] Entender `ARQUITECTURA_DIAGRAMA.txt`
  - [ ] Verificar que toda la info es correcta

- [ ] **Personalizar documentación**
  - [ ] Añadir tu nombre en el informe
  - [ ] Actualizar fecha de entrega
  - [ ] Añadir tu email de contacto (si aplica)
  - [ ] Revisar que no hay TODOs pendientes

### ✅ Fase 6: Video de Demostración (30-45 min)

- [ ] **Preparar demo**
  - [ ] Script de lo que vas a mostrar
  - [ ] Probar todo antes de grabar
  - [ ] Limpiar pantalla de elementos personales

- [ ] **Grabar video (máximo 5 minutos)**
  - [ ] Introducción (15 seg)
    - [ ] Nombre del proyecto
    - [ ] Objetivo

  - [ ] Demostración (3.5 min)
    - [ ] Mostrar arquitectura en `ARQUITECTURA_DIAGRAMA.txt` (30 seg)
    - [ ] Demostrar consulta por texto en Telegram (30 seg)
    - [ ] Demostrar consulta por voz en Telegram (45 seg)
    - [ ] Mostrar Dialogflow Console (intents, entities) (45 seg)
    - [ ] Mostrar código del webhook y RAG pipeline (30 seg)
    - [ ] Mostrar ChromaDB con documentos (30 seg)

  - [ ] Conclusión (30 seg)
    - [ ] Resumen de tecnologías
    - [ ] Resultados obtenidos

- [ ] **Editar y exportar**
  - [ ] Recortar partes innecesarias
  - [ ] Añadir títulos/transiciones (opcional)
  - [ ] Exportar en formato MP4
  - [ ] Verificar que dura < 5 minutos

### ✅ Fase 7: Empaquetado Final

- [ ] **Preparar archivos de código**
  - [ ] Ejecutar `git status` (si usas Git)
  - [ ] Verificar que `.gitignore` funciona
  - [ ] Asegurar que NO se incluyen:
    - [ ] `.env` (credenciales)
    - [ ] `service-account-key.json` (credenciales)
    - [ ] `chroma_db/` (base de datos local)
    - [ ] `__pycache__/` (archivos Python compilados)
    - [ ] Documentos médicos personales sensibles

- [ ] **Crear entregables**
  - [ ] Opción A: ZIP del proyecto
    ```bash
    # Comprimir proyecto excluyendo archivos grandes
    zip -r asistente-medico.zip . -x "chroma_db/*" "venv/*" "__pycache__/*" ".env"
    ```

  - [ ] Opción B: Repositorio Git
    - [ ] Crear repositorio privado en GitHub/GitLab
    - [ ] Push del código
    - [ ] Verificar que README.md se ve bien
    - [ ] Compartir link con permisos

- [ ] **Informe en PDF**
  - [ ] Convertir `INFORME_PROYECTO.md` a PDF
  - [ ] Verificar formato y imágenes
  - [ ] Verificar que diagrama se ve bien
  - [ ] Añadir portada si es necesario

## 📦 Estructura de Entrega Final

Tu entrega debe contener:

```
📁 Entregables/
├── 📄 INFORME_PROYECTO.pdf          ← Informe académico
├── 🎥 demo_asistente_medico.mp4     ← Video demostración (< 5 min)
├── 📁 asistente-medico.zip          ← Código fuente
│   ├── src/                          (código Python)
│   ├── dialogflow_config/            (configuración)
│   ├── documents/                    (documentos muestra)
│   ├── README.md                     (documentación)
│   ├── requirements.txt              (dependencias)
│   ├── .env.example                  (template variables)
│   └── ...
└── 📝 README_ENTREGA.txt            ← Instrucciones rápidas
```

**README_ENTREGA.txt** debe contener:

```txt
ASISTENTE MÉDICO VIRTUAL
========================

Autor: [Tu nombre]
Fecha: [Fecha de entrega]
Asignatura: Herramientas de IA Clásica

INSTRUCCIONES DE EJECUCIÓN:
---------------------------

1. Descomprimir asistente-medico.zip

2. Instalar dependencias:
   pip install -r requirements.txt

3. Configurar .env con tus API keys:
   - GEMINI_API_KEY
   - TELEGRAM_BOT_TOKEN

4. Ejecutar pipeline:
   python src/ocr_processor.py
   python src/vector_db_ingestion.py

5. Iniciar bot:
   python src/telegram_bot.py

Para más detalles, ver README.md

CONTENIDO:
----------
- INFORME_PROYECTO.pdf: Informe académico completo
- demo_asistente_medico.mp4: Video demostración
- asistente-medico.zip: Código fuente completo
```

## ✅ Checklist de Verificación Final

Antes de enviar, verifica:

- [ ] ✅ **Código funciona end-to-end**
  - [ ] Pipeline OCR → Ingesta → RAG funciona
  - [ ] Bot de Telegram responde correctamente
  - [ ] STT/TTS funciona con voz
  - [ ] (Opcional) Dialogflow + Webhook funciona

- [ ] ✅ **Documentación completa**
  - [ ] README.md claro y actualizado
  - [ ] INFORME_PROYECTO.pdf profesional
  - [ ] Diagramas de arquitectura incluidos
  - [ ] Instrucciones de instalación probadas

- [ ] ✅ **Video de calidad**
  - [ ] Duración < 5 minutos
  - [ ] Audio claro (sin ruidos)
  - [ ] Demuestra funcionalidades clave
  - [ ] Formato MP4

- [ ] ✅ **Requisitos cumplidos**
  - [ ] 10+ intenciones en Dialogflow
  - [ ] Entidades custom + regex
  - [ ] Gestión de contexto multi-turno
  - [ ] STT + TTS funcionando
  - [ ] OCR con regex validation
  - [ ] RAG con base vectorial
  - [ ] Manejo de casos sin información

- [ ] ✅ **Limpieza**
  - [ ] Sin archivos temporales
  - [ ] Sin credenciales en el código
  - [ ] Sin TODOs pendientes
  - [ ] Sin archivos personales sensibles

## 📧 Antes de Enviar

- [ ] **Revisar email de entrega**
  - [ ] Asunto claro: "Entrega Final - Herramientas IA Clásica - [Tu Nombre]"
  - [ ] Adjuntar todos los archivos
  - [ ] Verificar tamaño de archivos (< límite del email)
  - [ ] Incluir mensaje con:
    - [ ] Nombre completo
    - [ ] Resumen de 2-3 líneas del proyecto
    - [ ] Cualquier nota especial

- [ ] **Hacer backup**
  - [ ] Guardar copia en tu ordenador
  - [ ] Guardar copia en la nube
  - [ ] Verificar que puedes acceder a todo

## 🎉 ¡Listo para Entregar!

Una vez completado todo el checklist:

✅ Tu proyecto está completo
✅ Todos los requisitos cumplidos
✅ Documentación clara
✅ Video profesional
✅ Código limpio y funcional

**¡Felicidades! Estás listo para entregar un proyecto excelente.**

---

## 📞 Soporte

Si tienes problemas:

1. Revisa los logs en `logs/`
2. Ejecuta `python src/verify_setup.py`
3. Consulta el README.md completo
4. Revisa las instrucciones de Dialogflow

---

## 🎯 Criterios de Evaluación Recordatorio

Tu proyecto será evaluado en:

1. **Creatividad y originalidad** (caso de uso médico innovador) ✓
2. **Experiencia de usuario** (interfaz voz+texto fluida) ✓
3. **Completitud funcional** (todos los requisitos implementados) ✓
4. **Profundidad técnica** (RAG, Dialogflow, STT/TTS, OCR) ✓
5. **Calidad documentación** (README, informe, diagrama) ✓

**¡Mucha suerte con la entrega!** 🚀
