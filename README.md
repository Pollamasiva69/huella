# 🔐 Servidor de Huellas Digitales - U.are.U 4500

Sistema de captura y visualización de huellas digitales para el lector **U.are.U 4500** de Digital Persona.

## 📋 Características

- ✅ Interfaz web moderna y responsive
- ✅ Captura de huellas digitales en tiempo real
- ✅ Visualización de la imagen de la huella
- ✅ Información de calidad de captura
- ✅ Modo demostración (sin hardware)
- ✅ Compatible con Windows
- ✅ Servidor HTTP local incluido

## 🚀 Inicio Rápido (Windows)

### Método 1: Usando el archivo .bat (Más fácil)

1. **Doble clic** en `servidor.bat`
2. El navegador se abrirá automáticamente en `http://localhost:8080`
3. ¡Listo! Ya podés usar el sistema

### Método 2: Usando Python directamente

1. Abrí la **terminal** o **CMD** en esta carpeta
2. Ejecutá:
   ```bash
   python servidor.py
   ```
3. Abrí tu navegador en: `http://localhost:8080`

## 📦 Requisitos Previos

### 1. Python (Obligatorio para el servidor)

- **Descargar**: [Python 3.x](https://www.python.org/downloads/)
- Durante la instalación, **marcar** la opción: `Add Python to PATH`
- Verificar instalación:
  ```bash
  python --version
  ```

### 2. SDK de Digital Persona (Para usar el hardware real)

Para capturar huellas con el dispositivo U.are.U 4500 real, necesitás instalar:

#### Opción A: DigitalPersona WebSDK (Recomendado)
1. Descargá el **DigitalPersona WebSDK** desde el sitio oficial
2. Instalá el paquete en tu PC
3. Descargá el archivo `dp.websdk.client.bundle.js` del SDK
4. Copiá el archivo a esta carpeta (donde está el `index.html`)

#### Opción B: DigitalPersona U.are.U SDK
1. Descargá el SDK completo desde: [Digital Persona](https://www.digitalpersona.com/)
2. Instalá los drivers del U.are.U 4500
3. Instalá el componente Web SDK

### 3. Navegador Compatible

- Google Chrome (Recomendado)
- Microsoft Edge
- Firefox
- Opera

## 🎮 Modo Demostración

Si **NO** tenés el hardware U.are.U 4500 o el SDK instalado, el sistema funcionará en **modo demostración**:

- Genera huellas de ejemplo
- Permite probar la interfaz
- Simula el proceso de captura

## 📖 Cómo Usar

### 1. Iniciar el Servidor

```bash
# Windows
servidor.bat

# O con Python directamente
python servidor.py
```

### 2. Abrir en el Navegador

```
http://localhost:8080
```

### 3. Capturar Huellas

1. Click en **"Inicializar Lector"**
2. Esperá la confirmación de conexión
3. Click en **"Capturar Huella"**
4. Si tenés el hardware: colocá el dedo en el lector
5. Si estás en modo demo: se generará una huella de ejemplo

### 4. Botones Disponibles

- **🔵 Inicializar Lector**: Conecta con el dispositivo U.are.U 4500
- **🟢 Capturar Huella**: Inicia el proceso de captura
- **🔴 Limpiar**: Borra la huella mostrada
- **🔷 Info del Dispositivo**: Muestra información del hardware

## 🛠️ Configuración Avanzada

### Cambiar el Puerto del Servidor

Editar `servidor.py`, línea 14:

```python
PORT = 8080  # Cambiá este número
```

### Personalizar la Interfaz

El archivo `index.html` contiene todo el código HTML, CSS y JavaScript. Podés editarlo para:

- Cambiar colores y estilos
- Agregar funcionalidades
- Modificar textos

## 📁 Estructura del Proyecto

```
huella/
│
├── index.html                          # Aplicación web principal
├── servidor.py                         # Servidor HTTP en Python
├── servidor.bat                        # Script para Windows
├── README.md                           # Esta documentación
└── dp.websdk.client.bundle.js         # SDK de DigitalPersona (a descargar)
```

## 🔧 Solución de Problemas

### El servidor no inicia

**Error**: "Puerto 8080 ya está en uso"
- **Solución**: Cambiá el puerto en `servidor.py` o cerrá otros programas usando ese puerto

**Error**: "Python no encontrado"
- **Solución**: Instalá Python y asegurate de agregarlo al PATH

### No detecta el lector

**Problema**: Aparece "Modo demostración"
- **Causa**: El SDK no está instalado o el archivo `.js` no está en la carpeta
- **Solución**:
  1. Instalá el DigitalPersona WebSDK
  2. Copiá `dp.websdk.client.bundle.js` a la carpeta del proyecto

### El navegador no se abre automáticamente

- **Solución**: Abrí manualmente: `http://localhost:8080`

### Error al capturar la huella

1. Verificá que el dispositivo U.are.U 4500 esté conectado
2. Revisá que los drivers estén instalados
3. Probá reiniciar el navegador
4. Verificá que el SDK esté correctamente instalado

## 🌐 Acceso desde Otros Dispositivos

Para acceder desde otra PC en la misma red:

1. Obtené tu IP local:
   ```bash
   ipconfig  # Windows
   ```

2. Buscá tu IPv4 (ejemplo: `192.168.1.100`)

3. En otro dispositivo, accedé a:
   ```
   http://192.168.1.100:8080
   ```

⚠️ **Nota**: El lector debe estar conectado a la PC donde corre el servidor.

## 🔒 Seguridad

- Este servidor es solo para uso **local** y desarrollo
- **NO** expongas este servidor a Internet sin medidas de seguridad
- Para producción, implementá:
  - HTTPS
  - Autenticación
  - Validación de datos
  - Cifrado de huellas

## 📚 Recursos Adicionales

- [Documentación U.are.U 4500](https://www.digitalpersona.com/)
- [DigitalPersona WebSDK Docs](https://www.crossmatch.com/)
- [Python HTTP Server](https://docs.python.org/3/library/http.server.html)

## 🆘 Soporte

Si tenés problemas:

1. Revisá la sección "Solución de Problemas"
2. Verificá que todos los requisitos estén instalados
3. Revisá los logs en la consola del servidor
4. Revisá la consola del navegador (F12)

## 📝 Notas Importantes

- **Modo Demo**: Funciona sin hardware, ideal para pruebas de UI
- **Modo Real**: Requiere el SDK y el dispositivo U.are.U 4500
- **Compatibilidad**: Probado en Windows 10/11
- **Navegadores**: Chrome y Edge son los más compatibles con el SDK

## 🎯 Próximos Pasos

Para integrar esto en un sistema real:

1. **Backend**: Agregá endpoints para guardar las huellas
2. **Base de Datos**: Almacená las huellas de forma segura
3. **Autenticación**: Implementá login de usuarios
4. **Comparación**: Usá el SDK para comparar huellas
5. **API REST**: Creá una API para integrar con otros sistemas

## 📄 Licencia

Este proyecto es de código abierto para uso educativo y de desarrollo.

---

**Desarrollado para el lector U.are.U 4500 - Digital Persona**

¡Disfrutá capturando huellas! 👆🔐
