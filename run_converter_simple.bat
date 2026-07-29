@echo off
set PYTHONUTF8=1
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
echo 1. Conversor yt-dlp (RECOMENDADO - Videos, Playlists e Lote)
echo 2. Conversor pytube (Alternativo)
echo 3. Testar sistema yt-dlp
echo 4. Testar sistema pytube
echo 0. Sair
echo.

set choice=
set /p choice="Opcao: "

if "%choice%"=="1" goto opt1
if "%choice%"=="2" goto opt2
if "%choice%"=="3" goto opt3
if "%choice%"=="4" goto opt4
if "%choice%"=="0" goto opt0

echo.
echo Opcao invalida!
echo.
pause
goto menu

:opt1
echo.
echo Iniciando conversor yt-dlp...
echo.
python youtube_to_mp3_ytdlp.py
echo.
echo Pressione qualquer tecla para voltar ao menu...
pause >nul
goto menu

:opt2
echo.
echo Iniciando conversor pytube...
echo.
python youtube_to_mp3.py
echo.
echo Pressione qualquer tecla para voltar ao menu...
pause >nul
goto menu

:opt3
echo.
echo Testando sistema yt-dlp...
echo.
python test_ytdlp.py
echo.
echo Pressione qualquer tecla para voltar ao menu...
pause >nul
goto menu

:opt4
echo.
echo Testando sistema pytube...
echo.
python test_converter.py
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