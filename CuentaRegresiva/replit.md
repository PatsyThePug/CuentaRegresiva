# Project Documentation

## Overview

Este proyecto es un temporizador de cuenta regresiva con interfaz gráfica minimalista desarrollado en Python. La aplicación permite a los usuarios configurar un tiempo específico en minutos y segundos, iniciar, pausar y reiniciar el temporizador con una interfaz limpia y moderna.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Application Architecture
- **Lenguaje**: Python 3.11
- **Interfaz gráfica**: tkinter (incluido con Python)
- **Patrón de diseño**: Clase única con manejo de eventos
- **Threading**: Uso de hilos para el conteo no bloquear la interfaz

### Características principales
- Interfaz minimalista con diseño oscuro
- Configuración de tiempo en minutos y segundos
- Display grande del tiempo restante con cambio de colores
- Botones para iniciar, pausar y reiniciar
- Alertas visuales y sonoras al terminar
- Efecto de parpadeo al finalizar el conteo

### Archivos del proyecto
- `timer.py`: Aplicación principal del temporizador (interfaz gráfica tkinter)
- `terminal_timer.py`: Versión para terminal con interfaz interactiva
- `demo_timer.py`: Demostración automática del temporizador

### Ejecución
Para ejecutar el temporizador:

**Versión gráfica (tkinter):**
```bash
python timer.py
```

**Versión terminal (recomendada para Replit):**
```bash
python terminal_timer.py
```

**Demostración automática:**
```bash
python demo_timer.py
```

## Funcionalidades

### Interfaz de usuario
- **Campos de entrada**: Minutos y segundos (valores por defecto: 5:00)
- **Display central**: Muestra el tiempo restante en formato MM:SS
- **Controles**: Tres botones principales (Iniciar, Pausar, Reiniciar)
- **Retroalimentación visual**: Cambio de colores según tiempo restante
  - Azul: Más de 1 minuto
  - Naranja: Entre 10 segundos y 1 minuto  
  - Rojo: Últimos 10 segundos

### Características técnicas
- Validación de entrada numérica
- Manejo de hilos para conteo no bloqueante
- Centrado automático de ventana
- Mensajes de alerta al finalizar