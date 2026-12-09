# 🎯 Juego del Ahorcado — Entrega Final (Semana 8)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Estado](https://img.shields.io/badge/Estado-Versi%C3%B3n%20Final-2ea44f?style=for-the-badge)
![Modo](https://img.shields.io/badge/Interfaz-Consola%20CLI-0A66C2?style=for-the-badge)

> Aplicación interactiva de consola desarrollada en **Python** con arquitectura modular. Permite jugar partidas del Ahorcado eligiendo una palabra del `1` al `8` con su pista, validar entradas, sumar `+10` puntos por aparición, avanzar entre `6` estados/intentos en la horca, salir escribiendo `"salir"` y consultar el historial y las estadísticas de la sesión.

## 🔄 Evolución del Proyecto

`Juego-Betav1` *(Base inicial)* ──▶ `Juego-Betav2` *(Mejoras y depuración)* ──▶ `Juego-Versión-Final` *(Arquitectura modular y entrega final)*

| Versión | Enfoque Principal | Cambios y Mejoras Clave |
| :--- | :--- | :--- |
| **`Betav1`** | **Prototipo inicial** | Estructura base del juego del Ahorcado en consola, selección/adivinanza de palabras y lógica inicial de intentos. |
| **`Betav2`** | **Refinamiento y control** | Mayor estabilidad en el flujo de partida, validación de entradas y depuración de comportamientos de ronda. |
| **`Versión Final`** | **Modularización y cierre** | Separación entre `funciones_ahorcado.py` (`BANCO_PALABRAS` del `1` al `8` con pistas, `ESTADOS_HORCA`, `mostrar_menu`, `seleccionar_palabra`, `dibujar_horca`, `mostrar_estado`, `validar_letra`, `evaluar_letra` con `+10` pts, `jugar_partida` con `6` intentos y `"salir"`, y `mostrar_estadisticas`) y `AhorcadovFinal.py` (`main()`, bucle del menú e historial), respaldada con diagramas de flujo y arquitectura. |

> 💡 **¿Por qué este salto a la versión final?** Separar las funciones y estructuras de datos de la ejecución principal hace el código más fácil de leer, probar y mantener sin mezclar reglas del juego con el control de la sesión.

---

## 📁 Estructura del Repositorio

```text
Juego-del-ahorcado/
├── README.md
├── Juego-Betav1/                      # Primera versión de referencia
├── Juego-Betav2/                      # Segunda versión de referencia
└── Juego-Versión-Final/               # Entrega final modularizada
    ├── funciones_ahorcado.py
    ├── AhorcadovFinal.py
    ├── Diagrama-Flujo-JuegovFinal.png
    └── Diagrama_Arquitectura.png
