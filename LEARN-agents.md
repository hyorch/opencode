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
- Añadir restricciones de herramientas en **.opencode/opencode.json**

```json
{
  "$schema": "https://opencode.ai/config.json",
  "agents": {
    "implementer": {"model": "open/big/pickle"},
    "tester": {
      "permissions": [
        { "action": "edit", "resource": "*", "effect": "deny" },
        { "action": "edit", "resource": "tests/*", "effect": "allow" }
      ]
    }
  },
  "permissions": [
    { "action": "shell", "resource": "git push *", "effect": "deny" }
  ]
}
```


## Consejos

- Ojo con tener agentes trabajando en el mismo fichero.
- El contexto lleno empeora el resultado: usa subagentes.
- Hay trabajo de los subagentes, como ejecutar test, que luego puedes descargar, solamente necesitas saber si pasan.
- Si usas muchas herramientas, MCPs o instrucciones, divide en subagentes
- Un agente bien montando funciona mejor que varios subagentes.
- Dividir por zonas del proyecto, no por tarea.
- Agentes que van juntos siempre hay que fusionarlos
- La revisión tienen que ser un agente distinto al que implementa.


## Agentes por Rama (Claude)
Claude nos permite gestionar la rama en la que trabaja cada agente.
```bash
claude --worktree nombre_rama
```

OpenCode no cuenta con una función nativa integrada en su interfaz de terminal (TUI) equivalente al comando --worktree de herramientas como Claude Code.
Sin embargo, puedes usar git worktree con OpenCode de tres maneras principales:
• De forma manual en terminal. Creas el worktree con Git (git worktree add -b rama ../carpeta) y luego inicias una instancia independiente de OpenCode dentro de esa nueva carpeta para trabajar en paralelo sin conflictos.



## Proyecto MultiAgentes

- Orquestador (Agente)
- Implementador (subagente)
- Tester (subagente)
- Revisor (subagente)

### Paso 1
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


### Paso 2. Crear Agente Revisor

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

### Paso 3. Crear Agente Implementador

### Paso 4. Implementar Tester

### Paso 5. Implementar Orquestador
Implementar orquestador y probar.





