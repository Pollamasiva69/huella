#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Servidor HTTP simple para el sistema de captura de huellas U.are.U 4500
Compatible con Windows, Linux y macOS
"""

import http.server
import socketserver
import os
import sys
import webbrowser
from datetime import datetime

# Configuración
PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def log_message(self, format, *args):
        """Personalizar los mensajes de log"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {self.address_string()} - {format % args}")

    def end_headers(self):
        """Agregar headers CORS para permitir todas las peticiones"""
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()

def main():
    """Función principal para iniciar el servidor"""
    os.chdir(DIRECTORY)

    print("=" * 70)
    print("  SERVIDOR DE HUELLAS DIGITALES - U.are.U 4500")
    print("=" * 70)
    print(f"\n  📁 Directorio: {DIRECTORY}")
    print(f"  🌐 Puerto: {PORT}")
    print(f"  🕒 Iniciado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("\n" + "=" * 70)
    print(f"\n  ✅ Servidor ejecutándose en: http://localhost:{PORT}")
    print(f"  ✅ También accesible en: http://127.0.0.1:{PORT}")
    print("\n  💡 Abre tu navegador en la URL de arriba")
    print("  💡 Presiona Ctrl+C para detener el servidor")
    print("\n" + "=" * 70 + "\n")

    try:
        with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
            # Intentar abrir el navegador automáticamente
            try:
                webbrowser.open(f'http://localhost:{PORT}')
                print("  🌐 Abriendo navegador automáticamente...\n")
            except:
                pass

            print("  📡 Esperando conexiones...\n")
            httpd.serve_forever()

    except KeyboardInterrupt:
        print("\n\n" + "=" * 70)
        print("  ⏹️  Servidor detenido por el usuario")
        print("=" * 70 + "\n")
        sys.exit(0)
    except OSError as e:
        if e.errno == 98 or e.errno == 10048:  # Puerto en uso (Linux/Windows)
            print(f"\n  ❌ ERROR: El puerto {PORT} ya está en uso")
            print(f"  💡 Intenta cerrar otros servidores o cambia el puerto en el script")
        else:
            print(f"\n  ❌ ERROR: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n  ❌ ERROR inesperado: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
