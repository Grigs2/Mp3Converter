#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de teste para a versão yt-dlp do conversor
"""

import sys
from pathlib import Path

# Garante suporte a UTF-8 no Windows Console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass



def test_ytdlp_import():
    """Testa se o yt-dlp está instalado"""
    print("📦 Testando importação do yt-dlp...")
    
    try:
        import yt_dlp
        print(f"✅ yt-dlp - OK (versão: {yt_dlp.version.__version__})")
        return True
    except ImportError:
        print("❌ yt-dlp - Não instalado")
        print("   Execute: pip install yt-dlp")
        return False


def test_converter_import():
    """Testa se consegue importar o conversor yt-dlp"""
    print("\n🔧 Testando importação do conversor yt-dlp...")
    
    try:
        from youtube_to_mp3_ytdlp import YouTubeToMP3ConverterYtdlp
        print("✅ Importação do conversor yt-dlp - OK")
        return True
    except ImportError as e:
        print(f"❌ Importação do conversor yt-dlp - Falhou: {e}")
        return False


def test_converter_creation():
    """Testa se consegue criar uma instância do conversor yt-dlp"""
    print("\n🏗️ Testando criação do conversor yt-dlp...")
    
    try:
        from youtube_to_mp3_ytdlp import YouTubeToMP3ConverterYtdlp
        
        # Cria diretório de teste
        test_dir = Path("test_output_ytdlp")
        test_dir.mkdir(exist_ok=True)
        
        converter = YouTubeToMP3ConverterYtdlp(output_dir=str(test_dir))
        print("✅ Criação do conversor yt-dlp - OK")
        
        # Limpa diretório de teste
        if test_dir.exists():
            test_dir.rmdir()
        
        return True
        
    except Exception as e:
        print(f"❌ Criação do conversor yt-dlp - Falhou: {e}")
        return False


def test_video_info():
    """Testa se consegue obter informações de um vídeo"""
    print("\n📹 Testando obtenção de informações do vídeo...")
    
    try:
        from youtube_to_mp3_ytdlp import YouTubeToMP3ConverterYtdlp
        
        converter = YouTubeToMP3ConverterYtdlp()
        
        # URL de teste (vídeo público e popular)
        test_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
        
        print(f"   Testando com: {test_url}")
        info = converter.get_video_info(test_url)
        
        if info and info.get('title'):
            print(f"✅ Informações obtidas - OK")
            print(f"   Título: {info['title']}")
            print(f"   Duração: {info['duration']} segundos")
            return True
        else:
            print("❌ Falha ao obter informações")
            return False
        
    except Exception as e:
        print(f"❌ Teste de informações - Falhou: {e}")
        return False


def run_all_tests():
    """Executa todos os testes"""
    print("🧪 INICIANDO TESTES DO CONVERSOR YT-DLP")
    print("=" * 50)
    
    tests = [
        test_ytdlp_import,
        test_converter_import,
        test_converter_creation,
        test_video_info
    ]
    
    results = []
    
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"❌ Teste falhou com erro: {e}")
            results.append(False)
    
    # Resumo dos testes
    print("\n" + "=" * 50)
    print("📊 RESUMO DOS TESTES YT-DLP")
    print("=" * 50)
    
    passed = sum(results)
    total = len(results)
    
    for i, (test, result) in enumerate(zip(tests, results), 1):
        status = "✅ PASSOU" if result else "❌ FALHOU"
        test_name = test.__name__.replace('_', ' ').title()
        print(f"{i:2d}. {test_name:<30} {status}")
    
    print(f"\nResultado: {passed}/{total} testes passaram")
    
    if passed == total:
        print("\n🎉 Todos os testes passaram! O conversor yt-dlp está pronto!")
        print("\nPara usar:")
        print("  python youtube_to_mp3_ytdlp.py")
        print("  python youtube_to_mp3_ytdlp.py 'URL_DO_YOUTUBE'")
    else:
        print(f"\n⚠️  {total - passed} teste(s) falharam.")
        print("Por favor, corrija os problemas antes de usar o conversor.")
        
        if not test_ytdlp_import():
            print("\n💡 Dica: Execute pip install yt-dlp para instalar o yt-dlp")


if __name__ == "__main__":
    try:
        run_all_tests()
    except KeyboardInterrupt:
        print("\n\n⏹️ Testes interrompidos pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro durante os testes: {e}")
    
    print("\nPressione Enter para sair...")
    input() 