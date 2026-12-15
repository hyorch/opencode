# Curso Agentes

https://www.youtube.com/watch?v=0hsbPBLgMKQ

## Conceptos 

- Contexto: tokens que se almacenan de la sesion (instrucciones, archivos, salida de los comandos). Lo que no está en el contexto para el LLM no existe.
- Un nuevo agente comienza con el contexto en blanco.
- Un agente son cuatro piezas: modelo (cerebro), herramientas, instrucciones (qué hacer) y permisos (que puede y no puede hacer).
- Un subagente no ve la conversación del agente principal. Contexto reducido.
- El orquestador decide y reparte trabajo, no programa.
- El usuario puede llamar a los agentes o usar un orquestador como intermediario con todos los agentes.
- Un agente consume 4x de un chat.
- Multiagente multiplica el gasto de 1 agente.
- 1 solo agente puede ser más rápido en algunas ocasiones.


## Paso 1
Crear **AGENTS.md** con la descripción del proyecto de software en un nuevo repositorio Git.  

Arrancar Opencode y dar el primer promt para crear la aplicación con todas las reglas que describen la aplicación:

```txt
Crea una app de terminal en Python, sol con la biblioteca estándar, para dividir una cuenta entre varias personas.
Uso: python -m split_bill 60 Ana Luis Marta
Salia: una línea por persona, por ejemplo: "Ana: 20,00€"
Estructura:
- split_bill/core.py: parse_amount(text) convierte "12,50" o "12,5" en céntimos (int); split(total,people) devuelve un dict con lo que paga cada persona; format_euros(cents) devuelve "12,50 €".
- split_bill/cli.py: con main(argv) y split_bill/__main__.py.
- tests/ con unittest para core.py y cli.py .

Versión mínima: en split(), cada persona paga total // número de personas. Nada más: ni propinas, ni pesos, ni guardar datos.
Cuando termines, ejecuta python -m unittest.
```

## Paso 2. Crear Revisor

Fichero **.opencode/agents/revisor.md**.

```md
---
# Configuración para OpenCode
description: Revisor para ... Usar después de cualquier cambio
model:
color: "#dc4455"
permissions:
---
Texto plano con las instrucciones
```





