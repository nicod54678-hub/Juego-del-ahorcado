# 🎯 Juego del Ahorcado — Entrega Final (Semana 8)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Estado](https://img.shields.io/badge/Estado-Versi%C3%B3n%20Final-2ea44f?style=for-the-badge)
![Modo](https://img.shields.io/badge/Interfaz-Consola%20CLI-0A66C2?style=for-the-badge)
> Aplicación interactiva de consola desarrollada en **Python** con arquitectura modular. Permite jugar partidas del Ahorcado eligiendo una palabra del `1` al `8` con su pista, validar entradas, sumar puntos, registrar el historial de rondas y consultar estadísticas de la sesión.
## 🔄 Evolución del Proyecto

`Juego-Betav1` *(Base inicial)* ──▶ `Juego-Betav2` *(Mejoras y depuración)* ──▶ `Juego-Versión-Final` *(Arquitectura modular y entrega final)*

| Versión | Enfoque Principal | Cambios y Mejoras Clave |
| :--- | :--- | :--- |
| ![Betav1](https://img.shields.io/badge/Versi%C3%B3n-Betav1-6c757d?style=flat-square) | **Prototipo inicial** | Estructura base del juego del Ahorcado en consola, selección/adivinanza de palabras y lógica inicial de intentos. |
| ![Betav2](https://img.shields.io/badge/Versi%C3%B3n-Betav2-1f6feb?style=flat-square) | **Refinamiento y control** | Mayor estabilidad en el flujo de partida, validación más sólida de entradas y depuración de comportamientos de ronda. |
| ![Final](https://img.shields.io/badge/Versi%C3%B3n-Final%20(Semana%208)-2ea44f?style=flat-square) | **Modularización y cierre** | Separación limpia entre `funciones_ahorcado.py` (lógica, `BANCO_PALABRAS` del 1 al 8 con pistas, `ESTADOS_HORCA`, validación, tablero, `+10` pts por aparición, `6` intentos, `salir` y estadísticas) y `AhorcadovFinal.py` (`main()`, menú e historial), respaldada con diagramas de funcionalidad y arquitectura. |

> 💡 **¿Por qué este salto a la versión final?** Separar las funciones y estructuras de datos de la ejecución principal (`main()`) hace el código más fácil de leer, probar y mantener sin mezclar reglas con el control de la sesión.

---
## 🔄 Evolución del Proyecto

`Juego-Betav1` *(Base inicial)* ──▶ `Juego-Betav2` *(Mejoras y depuración)* ──▶ `Juego-Versión-Final` *(Arquitectura modular y entrega final)*

| Versión | Enfoque Principal | Cambios y Mejoras Clave |
| :--- | :--- | :--- |
| **`Betav1`** | **Prototipo inicial** | Estructura base del juego del Ahorcado en consola, selección/adivinanza de palabras y lógica inicial de intentos. |
| **`Betav2`** | **Refinamiento y control** | Mayor estabilidad en el flujo de partida, validación más sólida de entradas y depuración de comportamientos de ronda. |
| **`Versión Final` (Semana 8)** | **Modularización y cierre** | Separación limpia entre `funciones_ahorcado.py` (lógica, `BANCO_PALABRAS` del 1 al 8 con pistas, `ESTADOS_HORCA`, validación, tablero, `+10` pts por aparición, `6` intentos, `salir` y estadísticas) y `AhorcadovFinal.py` (`main()`, menú e historial), respaldada con diagramas de funcionalidad y arquitectura. |

> 💡 **¿Por qué este salto a la versión final?** Separar las funciones y estructuras de datos de la ejecución principal (`main()`) hace el código más fácil de leer, probar y mantener sin mezclar reglas con el control de la sesión.
## 📁 Estructura del Repositorio

```text
Juego-del-ahorcado/
├── README.md
├── Juego-Betav1/                  # Primera versión de referencia
├── Juego-Betav2/                  # Segunda versión de referencia
└── Juego-Versión-Final/           # Entrega final modularizada
    ├── funciones_ahorcado.py
    ├── AhorcadovFinal.py
    ├── Diagrama_Funcionalidad.png
    └── Diagrama_Arquitectura.png
