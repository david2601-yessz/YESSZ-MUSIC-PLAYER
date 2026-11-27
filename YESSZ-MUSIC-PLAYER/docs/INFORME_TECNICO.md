# INFORME TÉCNICO
## Proyecto: YESSZ MUSIC PLAYER

**Autor:** Jesús Muñoz  
**Lenguaje:** Python  
**Bibliotecas:** Tkinter y Pygame

### 1. Introducción

YESSZ MUSIC PLAYER es un reproductor de música desarrollado en Python como proyecto académico. Su propósito es permitir al usuario cargar y reproducir archivos de audio desde una interfaz gráfica sencilla.

### 2. Objetivo general

Desarrollar una aplicación de escritorio que permita administrar y reproducir canciones mediante programación orientada a objetos.

### 3. Tecnologías utilizadas

- Python: lenguaje de programación principal.
- Tkinter: creación de la interfaz gráfica.
- Pygame: reproducción de archivos de audio.

### 4. Estructura del sistema

El proyecto está organizado en módulos:

- **modelos:** contiene las clases Cancion y ListaReproduccion.
- **servicios:** contiene la clase base ReproductorBase y la implementación ReproductorPygame.
- **interfaz:** contiene la ventana principal y los controles del reproductor.
- **recursos:** destinada a los archivos de audio.
- **pruebas:** destinada a las pruebas del sistema.
- **docs:** contiene la documentación técnica.

### 5. Programación orientada a objetos

Se aplican conceptos de programación orientada a objetos:

- Encapsulamiento: protección de atributos internos mediante atributos privados.
- Herencia: ReproductorPygame hereda de ReproductorBase.
- Abstracción: ReproductorBase define operaciones que debe implementar el reproductor.
- Modularidad: el código está dividido en archivos con responsabilidades específicas.

### 6. Funcionalidades

- Cargar archivos de audio.
- Reproducir canciones.
- Pausar y reanudar la reproducción.
- Detener la música.
- Ajustar el volumen.
- Navegar entre canciones.

### 7. Instalación y ejecución

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar la aplicación:

```bash
python main.py
```

### 8. Conclusión

El desarrollo de YESSZ MUSIC PLAYER permitió aplicar conocimientos de Python y programación orientada a objetos. También permitió comprender la importancia de organizar un proyecto en módulos y conectar una interfaz gráfica con un servicio de reproducción de audio.
