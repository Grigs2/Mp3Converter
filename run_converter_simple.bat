@echo off
title Conversor YouTube para MP3 - Versao Simples
color 0A

:menu
cls
echo.
echo ========================================
echo    Conversor YouTube para MP3
echo ========================================
echo.

echo Escolha uma opcao:
echo.
echo 1. Conversor yt-dlp (RECOMENDADO)
echo 2. Conversor pytube (pode ter problemas)
echo 3. Testar sistema
echo 4. Sair
echo.

set /p choice="Opcao: "

if "%choice%"=="1" (
    echo.
    echo 🚀 Iniciando conversor yt-dlp...
    echo.
    python youtube_to_mp3_ytdlp.py
    echo.
    echo Pressione qualquer tecla para voltar ao menu...
    pause >nul
    goto menu
)

if "%choice%"=="2" (
    echo.
    echo 🚀 Iniciando conversor pytube...
    echo.
    python youtube_to_mp3.py
    echo.
    echo Pressione qualquer tecla para voltar ao menu...
    pause >nul
    goto menu
)

if "%choice%"=="3" (
    echo.
    echo 🧪 Testando sistema...
    echo.
    python test_ytdlp.py
    echo.
    echo Pressione qualquer tecla para voltar ao menu...
    pause >nul
    goto menu
)

if "%choice%"=="4" (
    echo.
    echo 👋 Ate logo!
    echo.
    pause
    exit
)

echo.
echo ❌ Opcao invalida
echo.
echo Pressione qualquer tecla para continuar...
pause >nul
goto menu 