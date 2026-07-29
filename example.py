#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exemplo de uso do Conversor YouTube para MP3
"""

import sys
from youtube_to_mp3 import YouTubeToMP3Converter

# Garante suporte a UTF-8 no Windows Console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass



def exemplo_basico():
    """Exemplo básico de conversão de um vídeo"""
    print("🎵 Exemplo Básico de Conversão")
    print("=" * 40)
    
    # Criar instância do conversor
    converter = YouTubeToMP3Converter(output_dir="exemplos")
    
    # URL de exemplo (substitua por uma URL real)
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    
    # Converter para MP3 com melhor qualidade
    resultado = converter.download_and_convert(url, quality="highest")
    
    if resultado:
        print(f"✅ Conversão bem-sucedida: {resultado}")
    else:
        print("❌ Falha na conversão")


def exemplo_conversao_lote():
    """Exemplo de conversão em lote"""
    print("\n🚀 Exemplo de Conversão em Lote")
    print("=" * 40)
    
    # Criar instância do conversor
    converter = YouTubeToMP3Converter(output_dir="exemplos_lote")
    
    # Lista de URLs (substitua por URLs reais)
    urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "https://www.youtube.com/watch?v=9bZkp7q19f0",
        "https://www.youtube.com/watch?v=kJQP7kiw5Fk"
    ]
    
    # Converter todos os vídeos com qualidade específica
    converter.batch_convert(urls, quality="192k")


def exemplo_qualidades_diferentes():
    """Exemplo com diferentes qualidades"""
    print("\n🎚️ Exemplo com Diferentes Qualidades")
    print("=" * 40)
    
    converter = YouTubeToMP3Converter(output_dir="exemplos_qualidade")
    
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    
    # Converter com diferentes qualidades
    qualidades = ["highest", "192k", "128k", "lowest"]
    
    for qualidade in qualidades:
        print(f"\n🔄 Convertendo com qualidade: {qualidade}")
        resultado = converter.download_and_convert(url, quality=qualidade)
        
        if resultado:
            print(f"✅ Sucesso: {resultado}")
        else:
            print(f"❌ Falha com qualidade {qualidade}")


def exemplo_personalizado():
    """Exemplo com configurações personalizadas"""
    print("\n⚙️ Exemplo com Configurações Personalizadas")
    print("=" * 40)
    
    # Criar conversor com diretório personalizado
    converter = YouTubeToMP3Converter(output_dir="meus_mp3s_personalizados")
    
    # Lista de vídeos com diferentes qualidades
    videos = [
        {"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ", "quality": "highest"},
        {"url": "https://www.youtube.com/watch?v=9bZkp7q19f0", "quality": "192k"},
        {"url": "https://www.youtube.com/watch?v=kJQP7kiw5Fk", "quality": "128k"}
    ]
    
    for i, video in enumerate(videos, 1):
        print(f"\n--- Vídeo {i}/{len(videos)} ---")
        print(f"URL: {video['url']}")
        print(f"Qualidade: {video['quality']}")
        
        resultado = converter.download_and_convert(video['url'], video['quality'])
        
        if resultado:
            print(f"✅ Conversão concluída: {resultado}")
        else:
            print(f"❌ Falha na conversão")


if __name__ == "__main__":
    print("🎵 Exemplos de Uso do Conversor YouTube para MP3")
    print("=" * 60)
    
    try:
        # Executar exemplos
        exemplo_basico()
        exemplo_conversao_lote()
        exemplo_qualidades_diferentes()
        exemplo_personalizado()
        
        print("\n🎉 Todos os exemplos foram executados!")
        
    except KeyboardInterrupt:
        print("\n\n⏹️ Execução interrompida pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro durante a execução: {str(e)}")
        print("💡 Verifique se o FFmpeg está instalado e as dependências estão corretas") 