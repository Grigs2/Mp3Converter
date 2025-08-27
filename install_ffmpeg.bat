@echo off
echo ========================================
echo    Instalador FFmpeg para Windows
echo ========================================
echo.

echo Este script ajudara voce a instalar o FFmpeg no Windows
echo.

echo 1. Baixando o FFmpeg...
echo    - Abrindo a pagina de download oficial...
start https://ffmpeg.org/download.html

echo.
echo 2. Instrucoes de instalacao:
echo    - Baixe a versao "Windows builds from gyan.dev"
echo    - Extraia o arquivo ZIP
echo    - Copie a pasta extraida para C:\ffmpeg
echo    - Adicione C:\ffmpeg\bin ao PATH do sistema
echo.

echo 3. Para adicionar ao PATH:
echo    - Pressione Win + R
echo    - Digite "sysdm.cpl" e pressione Enter
echo    - Vá para a aba "Avançado"
echo    - Clique em "Variáveis de Ambiente"
echo    - Em "Variáveis do Sistema", encontre "Path"
echo    - Clique em "Editar" e adicione "C:\ffmpeg\bin"
echo.

echo 4. Verificando se o FFmpeg foi instalado...
echo.

pause

echo Verificando instalacao...
ffmpeg -version >nul 2>&1
if %errorlevel% equ 0 (
    echo.
    echo ✅ FFmpeg instalado com sucesso!
    echo.
    echo Agora voce pode usar o conversor YouTube para MP3
    echo Execute: python youtube_to_mp3.py
) else (
    echo.
    echo ❌ FFmpeg nao foi encontrado
    echo.
    echo Por favor, siga as instrucoes acima e reinicie o terminal
    echo apos adicionar o FFmpeg ao PATH
)

echo.
pause 