@echo off
set PYTHONUTF8=1
title Conversor YouTube para MP3
color 0A

echo.
echo ========================================
echo    Conversor YouTube para MP3
echo ========================================
echo.

echo Verificando ambiente Python...
python --version >nul 2>&1
if %errorlevel% neq 0 goto no_python

echo [OK] Python encontrado
echo.

echo Verificando dependencias...
pip show pytube >nul 2>&1
if %errorlevel% neq 0 (
    echo [AVISO] Dependencias nao instaladas
    echo Instalando dependencias...
    pip install -r requirements.txt
)

echo [OK] Dependencias OK
echo.

echo Verificando FFmpeg...
ffmpeg -version >nul 2>&1
if %errorlevel% neq 0 goto no_ffmpeg

echo [OK] FFmpeg encontrado
echo.
echo Iniciando conversor...
echo.

:menu
cls
echo.
echo ========================================
echo    Conversor YouTube para MP3
echo ========================================
echo.
echo Escolha uma opcao:
echo 1. Conversor yt-dlp (RECOMENDADO)
echo 2. Conversor pytube (Alternativo)
echo 3. Testar sistema yt-dlp
echo 4. Testar sistema pytube
echo 5. Ver exemplos pytube
echo 0. Sair
echo.

set choice=
set /p choice="Opcao: "

if "%choice%"=="1" goto opt1
if "%choice%"=="2" goto opt2
if "%choice%"=="3" goto opt3
if "%choice%"=="4" goto opt4
if "%choice%"=="5" goto opt5
if "%choice%"=="0" goto opt0

echo.
echo Opcao invalida
echo.
pause
goto menu

:opt1
echo.
echo Iniciando modo interativo (yt-dlp)...
echo.
python youtube_to_mp3_ytdlp.py
echo.
echo Pressione qualquer tecla para voltar ao menu...
pause >nul
goto menu

:opt2
echo.
echo Iniciando modo interativo (pytube)...
echo.
python youtube_to_mp3.py
echo.
echo Pressione qualquer tecla para voltar ao menu...
pause >nul
goto menu

:opt3
echo.
echo Executando testes yt-dlp...
echo.
python test_ytdlp.py
echo.
echo Pressione qualquer tecla para voltar ao menu...
pause >nul
goto menu

:opt4
echo.
echo Executando testes pytube...
echo.
python test_converter.py
echo.
echo Pressione qualquer tecla para voltar ao menu...
pause >nul
goto menu

:opt5
echo.
echo Executando exemplos pytube...
echo.
python example.py
echo.
echo Pressione qualquer tecla para voltar ao menu...
pause >nul
goto menu

:opt0
echo.
echo Ate logo!
echo.
pause
exit /b 0

:no_python
echo [ERRO] Python nao encontrado!
echo Por favor, instale o Python 3.7+ primeiro.
echo.
pause
exit /b 1

:no_ffmpeg
echo [ERRO] FFmpeg nao encontrado!
echo Execute install_ffmpeg.bat ou instale o FFmpeg no sistema.
echo.
pause
goto menu