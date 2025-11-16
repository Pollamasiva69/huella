# 📥 Guía de Instalación del SDK DigitalPersona

Esta guía te ayudará a instalar el SDK necesario para usar el lector U.are.U 4500.

## 🎯 Opción 1: DigitalPersona WebSDK (Recomendado para Web)

### Paso 1: Descargar el SDK

**Fuentes oficiales:**

1. **HID Global (propietario actual de DigitalPersona)**
   - URL: https://www.hidglobal.com/
   - Busca: "DigitalPersona SDK" o "U.are.U SDK"

2. **Crossmatch (anteriormente propietario)**
   - URL: https://www.crossmatch.com/

3. **Distribuidores autorizados**
   - Contactá a tu distribuidor local de equipos biométricos

### Paso 2: Archivos Necesarios

Después de descargar e instalar el SDK, necesitás copiar estos archivos a la carpeta del proyecto:

```
dp.websdk.client.bundle.js       # Librería principal del WebSDK
```

### Paso 3: Ubicación de los Archivos

1. Instalá el SDK de DigitalPersona
2. Los archivos generalmente se encuentran en:
   ```
   C:\Program Files\DigitalPersona\WebSDK\
   C:\Program Files (x86)\DigitalPersona\WebSDK\
   ```

3. Copiá `dp.websdk.client.bundle.js` a la carpeta donde está `index.html`

### Paso 4: Verificar la Instalación

1. Ejecutá el servidor: `servidor.bat`
2. Abrí el navegador en `http://localhost:8080`
3. Click en "Inicializar Lector"
4. Si todo está bien, NO debería aparecer "Modo demostración"

## 🎯 Opción 2: DigitalPersona SDK Completo

### Para desarrollo avanzado con soporte nativo

**Incluye:**
- Drivers del U.are.U 4500
- ActiveX Controls
- WebSDK
- Ejemplos de código
- Documentación completa

**Instalación:**

1. **Descargar el instalador completo**
   - Archivo típico: `DigitalPersona_SDK_x.x.x.exe`

2. **Ejecutar el instalador**
   - Seguir el asistente de instalación
   - Seleccionar "Complete Installation"
   - Marcar: "Install U.are.U Device Drivers"

3. **Conectar el U.are.U 4500**
   - Windows detectará el dispositivo
   - Instalará los drivers automáticamente

4. **Verificar el dispositivo**
   - Ir a: Panel de Control → Dispositivos e Impresoras
   - Debe aparecer: "U.are.U 4500 Fingerprint Reader"

## 🔍 Verificar Drivers del Dispositivo

### Windows 10/11:

1. Presioná `Win + X`
2. Seleccioná "Administrador de dispositivos"
3. Expandí "Dispositivos biométricos"
4. Debe aparecer: **Digital Persona U.are.U 4500**

Si no aparece:
- Reconectá el USB
- Instalá los drivers manualmente desde el SDK

## 🧪 Probar el Dispositivo

### Usando la Aplicación de Prueba de DigitalPersona:

1. Abrí: `C:\Program Files\DigitalPersona\WebSDK\samples\`
2. Ejecutá algún ejemplo
3. Probá capturar una huella

### Usando Nuestro Sistema:

1. Ejecutá `servidor.bat`
2. Abrí `http://localhost:8080`
3. Click "Inicializar Lector"
4. Click "Capturar Huella"
5. Colocá el dedo en el sensor

## 📦 Estructura del SDK

```
DigitalPersona SDK/
│
├── Bin/                           # Ejecutables y DLLs
├── WebSDK/
│   ├── dp.websdk.client.bundle.js    # ← Lo que necesitás
│   ├── samples/                       # Ejemplos
│   └── docs/                          # Documentación
│
├── Drivers/                       # Drivers del hardware
├── Samples/                       # Ejemplos en varios lenguajes
└── Documentation/                 # Documentación completa
```

## 🌐 Alternativas si No Podés Descargar el SDK Oficial

### 1. npm package (no oficial, pero funcional)

```bash
npm install @digitalpersona/web-sdk
```

Luego buscá el archivo compilado en:
```
node_modules/@digitalpersona/web-sdk/dist/
```

### 2. CDN (si está disponible)

Algunas versiones están en CDNs públicos, pero no es lo más recomendable para producción.

### 3. Contactar a HID Global

Para obtener la versión oficial más reciente:
- Email: tech.support@hidglobal.com
- Teléfono: Contacto local de HID Global

## ⚠️ Notas Importantes

1. **Licencia**: Verificá los términos de licencia del SDK
2. **Versión**: Usá la versión más reciente compatible con U.are.U 4500
3. **Sistema Operativo**:
   - Windows 7/8/10/11 (32 o 64 bits)
   - El WebSDK funciona en navegadores modernos
4. **Permisos**: Algunas instalaciones requieren permisos de administrador

## 🔄 Actualizar el SDK

Si ya tenés una versión antigua:

1. Desinstalá la versión anterior desde Panel de Control
2. Reiniciá la computadora
3. Instalá la nueva versión
4. Actualizá el archivo `dp.websdk.client.bundle.js` en tu proyecto

## 🛠️ Troubleshooting

### El archivo .js no existe después de instalar

**Solución:**
- Buscá en todo el disco: `dp.websdk.client.bundle.js`
- Puede estar en subdirectorios del SDK
- Algunas versiones lo llaman diferente: `WebSdk.js` o `fingerprint.sdk.min.js`

### Error: "Cannot find module"

**Solución:**
- Verificá que el archivo esté en la misma carpeta que `index.html`
- Revisá el nombre exacto del archivo
- Abrí la consola del navegador (F12) para ver el error específico

### El dispositivo no se detecta

**Solución:**
1. Verificá los drivers en Administrador de dispositivos
2. Reconectá el USB
3. Probá otro puerto USB
4. Reiniciá la PC
5. Reinstalá los drivers

## 📞 Soporte Técnico

**HID Global (DigitalPersona):**
- Web: https://www.hidglobal.com/support
- Documentación: https://www.hidglobal.com/documentation

**Comunidad:**
- Stack Overflow: Tag `digitalpersona`
- GitHub: Buscá proyectos relacionados

## ✅ Checklist de Instalación

- [ ] SDK descargado
- [ ] SDK instalado
- [ ] Drivers del U.are.U 4500 instalados
- [ ] Dispositivo reconocido en Windows
- [ ] Archivo `dp.websdk.client.bundle.js` copiado al proyecto
- [ ] Servidor iniciado
- [ ] Navegador abierto en `http://localhost:8080`
- [ ] Lector inicializado correctamente
- [ ] Huella capturada exitosamente

## 🎓 Recursos de Aprendizaje

1. **Documentación oficial del SDK** (incluida en la instalación)
2. **Ejemplos de código** en la carpeta `samples/`
3. **API Reference** en la documentación del SDK

---

Si seguiste todos estos pasos y todavía tenés problemas, revisá los logs del servidor y la consola del navegador para más información sobre el error específico.
