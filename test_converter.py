#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de teste para verificar se o conversor está funcionando
"""

import sys
import subprocess
from pathlib import Path

# Garante suporte a UTF-8 no Windows Console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass



def test_python_version():
    """Testa se a versão do Python é compatível"""
    print("🐍 Testando versão do Python...")
    
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Versão muito antiga")
        print("   Requer Python 3.7+")
        return False


def test_dependencies():
    """Testa se as dependências estão instaladas"""
    print("\n📦 Testando dependências...")
    
    dependencies = ['pytube', 'requests', 'tqdm']
    all_ok = True
    
    for dep in dependencies:
        try:
            __import__(dep)
            print(f"✅ {dep} - OK")
        except ImportError:
            print(f"❌ {dep} - Não instalado")
            all_ok = False
    
    return all_ok


def test_ffmpeg():
    """Testa se o FFmpeg está instalado e funcionando"""
    print("\n🎬 Testando FFmpeg...")
    
    try:
        result = subprocess.run(
            ['ffmpeg', '-version'], 
            capture_output=True, 
            text=True, 
            check=True
        )
        
        # Extrai a versão do FFmpeg
        version_line = result.stdout.split('\n')[0]
        print(f"✅ FFmpeg - OK")
        print(f"   {version_line}")
        return True
        
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ FFmpeg - Não encontrado")
        print("   Execute install_ffmpeg.bat para instalar")
        return False


def test_import_converter():
    """Testa se consegue importar o conversor"""
    print("\n🔧 Testando importação do conversor...")
    
    try:
        from youtube_to_mp3 import YouTubeToMP3Converter
        print("✅ Importação do conversor - OK")
        return True
    except ImportError as e:
        print(f"❌ Importação do conversor - Falhou: {e}")
        return False


def test_converter_creation():
    """Testa se consegue criar uma instância do conversor"""
    print("\n🏗️ Testando criação do conversor...")
    
    try:
        from youtube_to_mp3 import YouTubeToMP3Converter
        
        # Cria diretório de teste
        test_dir = Path("test_output")
        test_dir.mkdir(exist_ok=True)
        
        converter = YouTubeToMP3Converter(output_dir=str(test_dir))
        print("✅ Criação do conversor - OK")
        
        # Limpa diretório de teste
        if test_dir.exists():
            test_dir.rmdir()
        
        return True
        
    except Exception as e:
        print(f"❌ Criação do conversor - Falhou: {e}")
        return False


def run_all_tests():
    """Executa todos os testes"""
    print("🧪 INICIANDO TESTES DO CONVERSOR YOUTUBE PARA MP3")
    print("=" * 60)
    
    tests = [
        test_python_version,
        test_dependencies,
        test_ffmpeg,
        test_import_converter,
        test_converter_creation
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
    print("\n" + "=" * 60)
    print("📊 RESUMO DOS TESTES")
    print("=" * 60)
    
    passed = sum(results)
    total = len(results)
    
    for i, (test, result) in enumerate(zip(tests, results), 1):
        status = "✅ PASSOU" if result else "❌ FALHOU"
        test_name = test.__name__.replace('_', ' ').title()
        print(f"{i:2d}. {test_name:<25} {status}")
    
    print(f"\nResultado: {passed}/{total} testes passaram")
    
    if passed == total:
        print("\n🎉 Todos os testes passaram! O conversor está pronto para uso.")
        print("\nPara usar:")
        print("  python youtube_to_mp3.py")
        print("  python example.py")
    else:
        print(f"\n⚠️  {total - passed} teste(s) falharam.")
        print("Por favor, corrija os problemas antes de usar o conversor.")
        
        if not test_ffmpeg():
            print("\n💡 Dica: Execute install_ffmpeg.bat para instalar o FFmpeg")
        
        if not test_dependencies():
            print("\n💡 Dica: Execute pip install -r requirements.txt para instalar as dependências")


if __name__ == "__main__":
    try:
        run_all_tests()
    except KeyboardInterrupt:
        print("\n\n⏹️ Testes interrompidos pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro durante os testes: {e}")
    
    print("\nPressione Enter para sair...")
    input() 