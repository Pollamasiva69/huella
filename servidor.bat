@echo off
REM Servidor HTTP para sistema de captura de huellas U.are.U 4500
REM Para Windows

title Servidor de Huellas U.are.U 4500

echo ======================================================================
echo   SERVIDOR DE HUELLAS DIGITALES - U.are.U 4500
echo ======================================================================
echo.

REM Verificar si Python esta instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo   [ERROR] Python no esta instalado
    echo.
    echo   Por favor instala Python desde: https://www.python.org/downloads/
    echo   Asegurate de marcar "Add Python to PATH" durante la instalacion
    echo.
    pause
    exit /b 1
)

echo   Iniciando servidor en el puerto 8080...
echo.

REM Ejecutar el servidor Python
python servidor.py

pause
