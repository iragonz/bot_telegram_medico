# Resumen de Configuracion Dialogflow ES - Asistente Medico Virtual

## Intents (16 total = 12 custom + 2 follow-up + Welcome + Fallback)

| # | Intent | Tipo | Webhook | Contextos | Entidades |
|---|--------|------|---------|-----------|-----------|
| 1 | Default Welcome Intent | Bienvenida | No | - | - |
| 2 | Default Fallback Intent | Fallback | No | - | - |
| 3 | consulta.medicamento | Custom | Si | Output: consulta-medicamento-followup (2) | @medicamento |
| 4 | consulta.dosis | Custom | Si | Output: consulta-dosis-followup (2) | @medicamento |
| 5 | consulta.efectos.secundarios | Custom | Si | Output: consulta-efectos-followup (2) | @medicamento |
| 6 | consulta.interacciones | Custom | Si | Output: consulta-interacciones-followup (2) | @medicamento x2 |
| 7 | consulta.almacenamiento | Custom | Si | Output: consulta-almacenamiento-followup (2) | @medicamento |
| 8 | consulta.contacto.profesional | Custom | Si | Output: consulta-contacto-followup (3) | @numero_telefono, @email_contacto, @codigo_postal |
| 9 | primeros.auxilios.quemadura | Custom | Si | Output: primeros-auxilios-followup (3) | - |
| 10 | primeros.auxilios.herida | Custom | Si | Output: primeros-auxilios-followup (3) | - |
| 11 | sintoma.fiebre | Custom | Si | Output: sintoma-fiebre-followup (2) | @sys.number |
| 12 | sintoma.dolor | Custom | Si | Output: sintoma-dolor-followup (2) | @sys.any |
| 13 | emergencia.detectar | Custom | Si | Output: emergencia-activa (5) | - |
| 14 | informacion.diabetes | Custom | Si | Output: informacion-diabetes-followup (2) | - |
| 15 | consulta.medicamento - si | Follow-up | Si | Input: consulta-medicamento-followup | - |
| 16 | consulta.medicamento - no | Follow-up | No | Input: consulta-medicamento-followup | - |

## Entidades

### Entidades Custom (lista con expansion automatica)
| Entidad | Tipo | isRegexp | Valores |
|---------|------|----------|---------|
| @medicamento | Lista | false | paracetamol, ibuprofeno, aspirina, amoxicilina, omeprazol, diclofenaco, loratadina, metformina, atorvastatina, losartan, salbutamol, prednisona, ciprofloxacino, ranitidina, naproxeno (15 valores con sinonimos) |

### Entidades Regex (expresiones regulares)
| Entidad | Tipo | isRegexp | Patron |
|---------|------|----------|--------|
| @numero_telefono | Regex | **true** | `(\+34)?[\s\-]?\d{3}[\s\-]?\d{3}[\s\-]?\d{3}` |
| @email_contacto | Regex | **true** | `[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}` |
| @codigo_postal | Regex | **true** | `\d{5}` |

### Entidades de Sistema
| Entidad | Uso |
|---------|-----|
| @sys.number | Temperatura en sintoma.fiebre |
| @sys.any | Parte del cuerpo en sintoma.dolor |

## Gestion de Contextos (conversaciones multi-turno)

```
Ejemplo de flujo multi-turno:

Usuario: "Que es el paracetamol?"
  -> Intent: consulta.medicamento
  -> Output context: consulta-medicamento-followup (lifespan: 2)
  -> Webhook genera respuesta con RAG

Usuario: "Si, cuentame mas"
  -> Intent: consulta.medicamento - si (input context: consulta-medicamento-followup)
  -> Webhook genera mas detalles

Usuario: "No, gracias"
  -> Intent: consulta.medicamento - no (input context: consulta-medicamento-followup)
  -> Respuesta: "De acuerdo. Si tienes otra pregunta..."
  -> Reset contexts
```

## Frases de Entrenamiento por Intent

### Default Welcome Intent (5 frases)
- "hola" / "buenos dias" / "buenas tardes" / "hola, necesito ayuda" / "saludos"

### consulta.medicamento (6 frases)
- "que es el [paracetamol]" / "para que sirve la [aspirina]" / "informacion sobre [ibuprofeno]"

### consulta.dosis (6 frases)
- "cual es la dosis de [paracetamol]" / "cuanto [ibuprofeno] debo tomar"

### consulta.efectos.secundarios (6 frases)
- "que efectos secundarios tiene el [paracetamol]" / "contraindicaciones del [omeprazol]"

### consulta.interacciones (6 frases)
- "puedo tomar [paracetamol] con [ibuprofeno]?" / "interacciones de [ibuprofeno]"

### consulta.almacenamiento (6 frases)
- "como se guarda el [paracetamol]?" / "necesita refrigeracion la [amoxicilina]?"

### consulta.contacto.profesional (8 frases)
- "necesito un medico" / "mi codigo postal es [28001]" / "mi telefono es [+34 612 345 678]"

### primeros.auxilios.quemadura (6 frases)
- "me queme" / "primeros auxilios para quemaduras" / "como tratar una quemadura"

### primeros.auxilios.herida (6 frases)
- "me corte" / "tengo una herida" / "como curar una herida"

### sintoma.fiebre (6 frases)
- "tengo fiebre" / "tengo [38] de temperatura" / "como bajar la fiebre"

### sintoma.dolor (6 frases)
- "me duele la [cabeza]" / "tengo dolor de [estomago]"

### emergencia.detectar (8 frases)
- "necesito ayuda urgente" / "es una emergencia" / "no puedo respirar"

### informacion.diabetes (7 frases)
- "que es la diabetes" / "sintomas de diabetes" / "niveles de glucosa"

### consulta.medicamento - si (5 frases)
- "si" / "si, cuentame mas" / "claro" / "dame mas informacion"

### consulta.medicamento - no (5 frases)
- "no" / "no, gracias" / "eso es todo" / "nada mas"

## Cumplimiento de Requisitos

- [x] Minimo 10 intents significativos (12 custom + 2 follow-up)
- [x] Default Welcome Intent
- [x] Default Fallback Intent
- [x] Entidades de sistema (@sys.number, @sys.any)
- [x] Entidades custom (@medicamento - lista con 15 valores)
- [x] **Entidades Regex** (@numero_telefono, @email_contacto, @codigo_postal)
- [x] Gestion de contexto (output/input contexts en intents)
- [x] Follow-up intents (consulta.medicamento - si/no)
- [x] Diseno robusto (fallback + fallback a RAG)
- [x] Webhook habilitado para respuestas dinamicas con RAG
- [x] Integracion con Telegram (texto + voz multimedia)
