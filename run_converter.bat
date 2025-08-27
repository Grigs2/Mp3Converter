@echo off
title Conversor YouTube para MP3
color 0A

echo.
echo ========================================
echo    Conversor YouTube para MP3
echo ========================================
echo.

echo Verificando ambiente Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python nao encontrado!
    echo Por favor, instale o Python 3.7+ primeiro
    echo.
    pause
    exit /b 1
)

echo ✅ Python encontrado
echo.

echo Verificando dependencias...
pip show pytube >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  Dependencias nao instaladas
    echo Instalando dependencias...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo ❌ Falha ao instalar dependencias
        echo.
        echo Pressione qualquer tecla para continuar...
        pause >nul
        goto menu
    )
    echo ✅ Dependencias instaladas
)

echo ✅ Dependencias OK
echo.

echo Verificando FFmpeg...
ffmpeg -version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ FFmpeg nao encontrado!
    echo.
    echo Para instalar o FFmpeg:
    echo 1. Execute install_ffmpeg.bat
    echo 2. Ou baixe manualmente de https://ffmpeg.org/download.html
    echo.
    echo Apos instalar, reinicie este script
    echo.
    pause
    goto menu
)

echo ✅ FFmpeg encontrado
echo.

echo 🎵 Iniciando conversor...
echo.

:menu
echo Escolha uma opcao:
echo 1. Modo interativo (pytube)
echo 2. Modo interativo (yt-dlp) - RECOMENDADO
echo 3. Testar sistema pytube
echo 4. Testar sistema yt-dlp
echo 5. Ver exemplos pytube
echo 6. Ver exemplos yt-dlp
echo 7. Sair
echo.

set /p choice="Opcao: "

if "%choice%"=="1" (
    echo.
    echo 🚀 Iniciando modo interativo (pytube)...
    echo.
    python youtube_to_mp3.py
    if %errorlevel% neq 0 (
        echo.
        echo ⚠️  O script pytube encontrou um erro
        echo Recomendamos usar a opcao 2 (yt-dlp) que e mais estavel
    )
    echo.
    echo Pressione qualquer tecla para voltar ao menu...
    pause >nul
    goto menu
)

if "%choice%"=="2" (
    echo.
    echo 🚀 Iniciando modo interativo (yt-dlp)...
    echo.
    python youtube_to_mp3_ytdlp.py
    if %errorlevel% neq 0 (
        echo.
        echo ⚠️  O script yt-dlp encontrou um erro
        echo Verifique se yt-dlp esta instalado: pip install yt-dlp
    )
    echo.
    echo Pressione qualquer tecla para voltar ao menu...
    pause >nul
    goto menu
)

if "%choice%"=="3" (
    echo.
    echo 🧪 Executando testes pytube...
    echo.
    python test_converter.py
    if %errorlevel% neq 0 (
        echo.
        echo ⚠️  Os testes pytube falharam
        echo Recomendamos usar a opcao 4 (yt-dlp) que e mais estavel
    )
    echo.
    echo Pressione qualquer tecla para voltar ao menu...
    pause >nul
    goto menu
)

if "%choice%"=="4" (
    echo.
    echo 🧪 Executando testes yt-dlp...
    echo.
    python test_ytdlp.py
    if %errorlevel% neq 0 (
        echo.
        echo ⚠️  Os testes yt-dlp falharam
        echo Verifique se yt-dlp esta instalado: pip install yt-dlp
    )
    echo.
    echo Pressione qualquer tecla para voltar ao menu...
    pause >nul
    goto menu
)

if "%choice%"=="5" (
    echo.
    echo 📚 Executando exemplos pytube...
    echo.
    python example.py
    if %errorlevel% neq 0 (
        echo.
        echo ⚠️  Os exemplos pytube falharam
        echo Recomendamos usar a opcao 6 (yt-dlp) que e mais estavel
    )
    echo.
    echo Pressione qualquer tecla para voltar ao menu...
    pause >nul
    goto menu
)

if "%choice%"=="6" (
    echo.
    echo 📚 Executando exemplos yt-dlp...
    echo.
    python youtube_to_mp3_ytdlp.py
    if %errorlevel% neq 0 (
        echo.
        echo ⚠️  Os exemplos yt-dlp falharam
        echo Verifique se yt-dlp esta instalado: pip install yt-dlp
    )
    echo.
    echo Pressione qualquer tecla para voltar ao menu...
    pause >nul
    goto menu
)

if "%choice%"=="7" (
    echo.
    echo 👋 Ate logo!
    echo.
    pause
    exit /b 0
)

echo.
echo ❌ Opcao invalida
echo.
echo Pressione qualquer tecla para continuar...
pause >nul
goto menu 