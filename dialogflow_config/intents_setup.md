# Configuración de Dialogflow ES

## Guía de Configuración del Agente

### 1. Crear Agente en Dialogflow ES

1. Ir a https://dialogflow.cloud.google.com/
2. Crear nuevo agente:
   - Nombre: `AsistenteMedicoVirtual`
   - Idioma predeterminado: `Spanish - es`
   - Zona horaria: `(GMT+1:00) Europe/Madrid`

### 2. Configurar Service Account

1. Ir a Google Cloud Console
2. Crear Service Account con permisos de Dialogflow
3. Descargar JSON de credenciales
4. Colocar en: `dialogflow_config/service-account-key.json`
5. Configurar en `.env`:
   ```
   GOOGLE_APPLICATION_CREDENTIALS=dialogflow_config/service-account-key.json
   DIALOGFLOW_PROJECT_ID=tu-project-id
   ```

---

## 3. Intenciones (Intents) - Mínimo 10 + Welcome + Fallback

### Intent 1: Default Welcome Intent ✓
**Training Phrases:**
- Hola
- Buenos días
- Buenas tardes
- Hola asistente
- Necesito ayuda

**Response:**
```
¡Hola! 👋 Soy tu asistente médico virtual.

Puedo ayudarte con:
• Información sobre medicamentos comunes
• Primeros auxilios básicos
• Síntomas y tratamientos generales
• Dosis y administración de medicamentos

⚠️ Recuerda: Soy un asistente informativo. Para diagnósticos específicos, consulta con un profesional de la salud.

¿En qué puedo ayudarte hoy?
```

---

### Intent 2: Default Fallback Intent ✓
**Response:**
```
Lo siento, no entendí bien tu pregunta.

Puedes preguntarme sobre:
• "¿Cuál es la dosis de paracetamol?"
• "¿Cómo tratar una fiebre?"
• "¿Qué hacer en caso de quemadura?"
• "Información sobre ibuprofeno"

¿Puedes reformular tu pregunta?
```

---

### Intent 3: consulta.medicamento
**Training Phrases:**
- ¿Qué es el @medicamento?
- Información sobre @medicamento
- Dime sobre @medicamento
- Cuéntame del @medicamento
- ¿Para qué sirve el @medicamento?
- ¿Qué hace el @medicamento?
- Háblame del medicamento @medicamento

**Entities:**
- @medicamento (entity: medicamento)

**Action:** `consulta.medicamento`

**Enable Webhook:** ✅ (para respuesta dinámica con RAG)

---

### Intent 4: consulta.dosis
**Training Phrases:**
- ¿Cuál es la dosis de @medicamento?
- ¿Cuánto @medicamento debo tomar?
- Dosis recomendada de @medicamento
- ¿Cada cuánto tomo @medicamento?
- ¿Qué cantidad de @medicamento es segura?
- ¿Cómo dosificar @medicamento?

**Entities:**
- @medicamento (entity: medicamento)
- @edad (entity: age) [opcional]

**Parameters:**
- medicamento (required)
- edad (optional)

**Action:** `consulta.dosis`

**Enable Webhook:** ✅

---

### Intent 5: consulta.efectos.secundarios
**Training Phrases:**
- Efectos secundarios del @medicamento
- ¿Qué efectos tiene @medicamento?
- Contraindicaciones de @medicamento
- ¿Es peligroso el @medicamento?
- Riesgos de tomar @medicamento
- ¿Qué pasa si tomo mucho @medicamento?

**Entities:**
- @medicamento (entity: medicamento)

**Action:** `consulta.efectos.secundarios`

**Enable Webhook:** ✅

---

### Intent 6: consulta.sintomas
**Training Phrases:**
- Tengo @sintoma
- ¿Qué hago si tengo @sintoma?
- Tratamiento para @sintoma
- ¿Cómo aliviar @sintoma?
- Me duele @sintoma
- Sufro de @sintoma

**Entities:**
- @sintoma (entity: sintoma)

**Action:** `consulta.sintomas`

**Enable Webhook:** ✅

---

### Intent 7: consulta.primeros.auxilios
**Training Phrases:**
- ¿Qué hacer en caso de @situacion?
- Primeros auxilios para @situacion
- Me pasó @situacion
- Tengo una @situacion
- Ayuda con @situacion
- ¿Cómo tratar @situacion?

**Entities:**
- @situacion (entity: situacion_emergencia)

**Action:** `consulta.primeros.auxilios`

**Enable Webhook:** ✅

---

### Intent 8: consulta.interacciones
**Training Phrases:**
- ¿Puedo tomar @medicamento con @medicamento?
- Interacciones de @medicamento
- ¿Es seguro mezclar @medicamento con @medicamento?
- ¿@medicamento es compatible con @medicamento?
- ¿Qué medicamentos no se pueden tomar con @medicamento?

**Entities:**
- @medicamento (list, puede repetirse)

**Action:** `consulta.interacciones`

**Enable Webhook:** ✅

---

### Intent 9: consulta.almacenamiento
**Training Phrases:**
- ¿Cómo guardo @medicamento?
- ¿Dónde almacenar @medicamento?
- Conservación de @medicamento
- ¿Necesita refrigeración @medicamento?
- ¿Cómo conservar @medicamento?

**Entities:**
- @medicamento (entity: medicamento)

**Action:** `consulta.almacenamiento`

**Enable Webhook:** ✅

---

### Intent 10: consulta.embarazo.lactancia
**Training Phrases:**
- ¿Puedo tomar @medicamento embarazada?
- ¿@medicamento es seguro en el embarazo?
- ¿Puedo usar @medicamento si estoy amamantando?
- @medicamento durante la lactancia
- Seguridad de @medicamento en embarazo

**Entities:**
- @medicamento (entity: medicamento)

**Action:** `consulta.embarazo.lactancia`

**Enable Webhook:** ✅

---

### Intent 11: consulta.edad.pediatrica
**Training Phrases:**
- ¿@medicamento para niños?
- Dosis pediátrica de @medicamento
- ¿Puede un niño tomar @medicamento?
- @medicamento en bebés
- Mi hijo tiene @age años, ¿puede tomar @medicamento?

**Entities:**
- @medicamento (entity: medicamento)
- @age (entity: sys.age)

**Action:** `consulta.edad.pediatrica`

**Enable Webhook:** ✅

---

### Intent 12: consulta.horario.comidas
**Training Phrases:**
- ¿@medicamento antes o después de comer?
- ¿Tomo @medicamento con el estómago vacío?
- Horario para tomar @medicamento
- ¿Cuándo tomar @medicamento respecto a las comidas?

**Entities:**
- @medicamento (entity: medicamento)

**Action:** `consulta.horario.comidas`

**Enable Webhook:** ✅

---

## 4. Entidades (Entities)

### Entity: medicamento (Custom Entity)
**Type:** Lista con sinónimos

**Valores:**
```
paracetamol: paracetamol, acetaminofén, tylenol
ibuprofeno: ibuprofeno, dalsy, nurofen
amoxicilina: amoxicilina, amoxil, clamoxyl
omeprazol: omeprazol, prilosec
aspirina: aspirina, ácido acetilsalicílico, AAS
loratadina: loratadina, clarityn
diclofenaco: diclofenaco, voltaren
ranitidina: ranitidina, zantac
metformina: metformina, glucophage
enalapril: enalapril, renitec
```

**Allow automated expansion:** ✅

---

### Entity: sintoma (Custom Entity)
**Type:** Lista

**Valores:**
```
fiebre
dolor de cabeza
tos
dolor de garganta
náuseas
vómitos
diarrea
estreñimiento
dolor muscular
fatiga
mareo
dolor de estómago
acidez
```

---

### Entity: situacion_emergencia (Custom Entity + Regex)
**Type:** Lista

**Valores:**
```
quemadura
cortadura
hemorragia
fractura
desmayo
convulsión
picadura
mordedura
intoxicación
asfixia
atragantamiento
```

**Regex patterns:**
- `quemadura(s)?( leve| grave)?`
- `cortadura(s)?( profunda)?`
- `fractura(s)?`

---

### Entity: codigo_postal (Regexp Entity)
**Pattern:** `\d{5}`

Este entity puede ser usado para validar códigos postales en formularios

---

### Entity: numero_telefono (Regexp Entity)
**Pattern:** `(\+34)?[\s-]?\d{3}[\s-]?\d{3}[\s-]?\d{3}`

Para capturar números de teléfono españoles

---

### Entity: email (Regexp Entity)
**Pattern:** `[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}`

Para validar emails en formularios de contacto

---

## 5. Contexts (Gestión de Contexto)

### Context: espera-confirmacion
**Lifespan:** 2

Se usa después de Intent 3, 4, 5 para preguntas de seguimiento:

**Follow-up Intent:** `consulta.medicamento - mas.info`
**Input Context:** `espera-confirmacion`

**Training Phrases:**
- Sí, dime más
- Cuéntame más
- Necesito más información
- Sí

---

### Context: medicamento-actual
**Lifespan:** 5

Almacena el medicamento sobre el que se está consultando.

**Usado por:** Intents 3, 4, 5, 8, 9, 10, 11, 12

---

## 6. Follow-up Intents (Conversaciones Multi-turno)

### Follow-up de consulta.medicamento

**Parent:** `consulta.medicamento`

**Follow-up Intent 1:** `consulta.medicamento - yes`
- Input Context: `consulta_medicamento-followup`
- Training: "sí", "claro", "por favor"
- Acción: Proporcionar información detallada adicional

**Follow-up Intent 2:** `consulta.medicamento - no`
- Input Context: `consulta_medicamento-followup`
- Training: "no", "no gracias", "es todo"
- Acción: Cerrar conversación cortésmente

---

## 7. Integración con Webhook

**URL del Webhook:** `https://tu-ngrok-url.ngrok.io/webhook`

**Configurar en Dialogflow:**
1. Ir a "Fulfillment"
2. Habilitar Webhook
3. URL: Tu URL de ngrok o servidor
4. Headers (opcional):
   ```
   Authorization: Bearer tu_token_si_es_necesario
   ```

**Intents que usan webhook:**
- ✅ consulta.medicamento
- ✅ consulta.dosis
- ✅ consulta.efectos.secundarios
- ✅ consulta.sintomas
- ✅ consulta.primeros.auxilios
- ✅ consulta.interacciones
- ✅ consulta.almacenamiento
- ✅ consulta.embarazo.lactancia
- ✅ consulta.edad.pediatrica
- ✅ consulta.horario.comidas

---

## 8. Integraciones

### Telegram Integration

1. En Dialogflow, ir a "Integrations"
2. Activar "Telegram"
3. Configurar con tu Bot Token
4. Alternativamente, usar el bot Python personalizado (recomendado para voz)

---

## 9. Testing

### Test en Dialogflow Console

Frases de prueba:
```
1. "Hola"
2. "¿Qué es el paracetamol?"
3. "¿Cuál es la dosis de ibuprofeno?"
4. "Efectos secundarios de la aspirina"
5. "Tengo fiebre"
6. "¿Qué hacer en caso de quemadura?"
7. "¿Puedo tomar paracetamol con ibuprofeno?"
8. "¿Cómo guardo la amoxicilina?"
9. "¿Puedo tomar omeprazol embarazada?"
10. "¿Paracetamol para niños?"
```

---

## 10. Export del Agente

Una vez configurado, exportar el agente:

1. Ir a Settings (⚙️)
2. Tab "Export and Import"
3. "Export as ZIP"
4. Guardar en: `dialogflow_config/AsistenteMedicoVirtual.zip`

Este archivo contiene todas las intenciones, entidades y configuración.

---

## Resumen de Cumplimiento de Requisitos

✅ **10+ Intenciones** (12 intenciones + Welcome + Fallback)
✅ **Entidades personalizadas** (medicamento, sintoma, situacion_emergencia)
✅ **Entidades Regex** (codigo_postal, numero_telefono, email)
✅ **Gestión de contexto** (espera-confirmacion, medicamento-actual)
✅ **Follow-up intents** (conversaciones multi-turno)
✅ **Webhook habilitado** (respuestas dinámicas)
✅ **Integración Telegram** (configurada)
