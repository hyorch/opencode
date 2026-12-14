---
description: Revisa el código Python del proyecto y aplica mejores prácticas de calidad, estilo y seguridad.
agent: build
---

## Descripción

Esta skill revisa el código Python del proyecto (`app.py` y otros archivos `.py`) y aplica prácticas recomendadas para mejorar la calidad, mantenibilidad y seguridad del código. Utiliza herramientas de linting, formateo y análisis estático para identificar y corregir problemas comunes.

## Qué hace

1. **Análisis estático**: Ejecuta `pyflakes` o `ruff` para detectar errores y malas prácticas.
2. **Formateo**: Corre `black` para estandarizar la indentación y espaciado.
3. **Orden de imports**: Aplica `isort` para organizar las importaciones alfabéticamente.
4. **Sugerencias de tipo**: Propone añadir type hints donde sea apropiado.
5. **Documentación**: Verifica la existencia de docstrings y comentarios.
6. **Buenas prácticas**: Detecta y sugiere mejoras para código seguro y eficiente.

## Archivos objetivo

Por defecto revisa todos los archivos `.py` del repositorio. El archivo principal es `app.py`.

## Comandos asociados

Esta skill no define comandos `opencode` propios, pero puede invocarse desde la TUI o integrarse en flujos de trabajo personalizados.

## Ejemplo de uso

```bash
# Desde la TUI de opencode:
/python-code-review

# O ejecutando los pasos manualmente:
black app.py
isort app.py
ruff check app.py
```

## Prácticas recomendadas aplicadas

- **PEP 8**: Cumplimiento de las guías de estilo de Python.
- **Type hints**: Uso de anotaciones de tipo donde aporta claridad.
- **Docstrings**: Documentación de funciones y módulos con docstrings de Google o NumPy style.
- **Security**: Detección de patrones inseguros (hardcoded secrets, eval, etc.).
- **Performance**: Identificación de algoritmos ineficientes o uso innecesario de recursos.