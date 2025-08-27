#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversor de YouTube para MP3 usando yt-dlp
Versão alternativa mais robusta e atualizada
"""

import os
import sys
import subprocess
import re
from pathlib import Path
import yt_dlp
from tqdm import tqdm


class YouTubeToMP3ConverterYtdlp:
    def __init__(self, output_dir="downloads"):
        """
        Inicializa o conversor usando yt-dlp
        
        Args:
            output_dir (str): Diretório onde os arquivos serão salvos
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # Verifica se o ffmpeg está instalado
        self._check_ffmpeg()
        
        # Configurações do yt-dlp
        self.ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': str(self.output_dir / '%(title)s.%(ext)s'),
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'postprocessor_args': [
                '-ar', '44100',
                '-ac', '2',
                '-b:a', '192k'
            ],
            'writesubtitles': False,
            'writeautomaticsub': False,
            'ignoreerrors': False,
            'no_warnings': False,
            'quiet': False,
            'verbose': True
        }
    
    def _check_ffmpeg(self):
        """Verifica se o ffmpeg está disponível no sistema"""
        try:
            subprocess.run(['ffmpeg', '-version'], 
                         capture_output=True, check=True)
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("❌ ERRO: ffmpeg não encontrado!")
            print("Por favor, instale o ffmpeg:")
            print("  Windows: https://ffmpeg.org/download.html")
            print("  macOS: brew install ffmpeg")
            print("  Ubuntu/Debian: sudo apt install ffmpeg")
            sys.exit(1)
    
    def _sanitize_filename(self, filename):
        """Remove caracteres inválidos do nome do arquivo"""
        # Remove caracteres inválidos para nomes de arquivo
        filename = re.sub(r'[<>:"/\\|?*]', '', filename)
        # Remove espaços extras e substitui por underscore
        filename = re.sub(r'\s+', '_', filename)
        return filename
    
    def download_and_convert(self, url, quality='192k'):
        """
        Baixa um vídeo do YouTube e converte para MP3
        
        Args:
            url (str): URL do vídeo do YouTube
            quality (str): Qualidade do áudio ('192k', '128k', '96k', '64k')
        
        Returns:
            str: Caminho do arquivo MP3 convertido
        """
        try:
            print(f"🎬 Baixando vídeo: {url}")
            
            # Atualiza configurações de qualidade
            self.ydl_opts['postprocessor_args'] = [
                '-ar', '44100',
                '-ac', '2',
                '-b:a', quality
            ]
            
            # Cria instância do yt-dlp
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                # Obtém informações do vídeo
                info = ydl.extract_info(url, download=False)
                
                if not info:
                    raise Exception("Não foi possível obter informações do vídeo")
                
                print(f"📹 Título: {info.get('title', 'Desconhecido')}")
                print(f"⏱️  Duração: {info.get('duration', 0)} segundos")
                print(f"🎵 Qualidade: {quality}")
                
                # Baixa e converte o vídeo
                print("⬇️  Baixando e convertendo...")
                ydl.download([url])
                
                # Procura o arquivo MP3 criado
                mp3_files = list(self.output_dir.glob("*.mp3"))
                if mp3_files:
                    # Pega o arquivo mais recente
                    latest_file = max(mp3_files, key=lambda x: x.stat().st_mtime)
                    print(f"✅ Conversão concluída: {latest_file}")
                    return str(latest_file)
                else:
                    raise Exception("Arquivo MP3 não foi criado")
                
        except Exception as e:
            print(f"❌ Erro: {str(e)}")
            return None
    
    def batch_convert(self, urls, quality='192k'):
        """
        Converte múltiplos vídeos em lote
        
        Args:
            urls (list): Lista de URLs do YouTube
            quality (str): Qualidade dos vídeos
        """
        print(f"🚀 Iniciando conversão em lote de {len(urls)} vídeos")
        
        successful = 0
        failed = 0
        
        for i, url in enumerate(urls, 1):
            print(f"\n--- Vídeo {i}/{len(urls)} ---")
            result = self.download_and_convert(url, quality)
            
            if result:
                successful += 1
            else:
                failed += 1
        
        print(f"\n📊 Resumo da conversão em lote:")
        print(f"✅ Sucessos: {successful}")
        print(f"❌ Falhas: {failed}")
    
    def get_video_info(self, url):
        """
        Obtém informações do vídeo sem baixar
        
        Args:
            url (str): URL do vídeo do YouTube
        
        Returns:
            dict: Informações do vídeo
        """
        try:
            with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
                info = ydl.extract_info(url, download=False)
                return {
                    'title': info.get('title'),
                    'duration': info.get('duration'),
                    'uploader': info.get('uploader'),
                    'view_count': info.get('view_count'),
                    'like_count': info.get('like_count'),
                    'description': info.get('description', '')[:200] + '...' if info.get('description') else ''
                }
        except Exception as e:
            print(f"❌ Erro ao obter informações: {str(e)}")
            return None


def main():
    """Função principal"""
    print("🎵 Conversor YouTube para MP3 (yt-dlp)")
    print("=" * 45)
    
    # Verifica argumentos da linha de comando
    if len(sys.argv) > 1:
        url = sys.argv[1]
        quality = sys.argv[2] if len(sys.argv) > 2 else '192k'
        
        converter = YouTubeToMP3ConverterYtdlp()
        converter.download_and_convert(url, quality)
    else:
        # Modo interativo
        converter = YouTubeToMP3ConverterYtdlp()
        
        while True:
            print("\nEscolha uma opção:")
            print("1. Converter um vídeo")
            print("2. Conversão em lote")
            print("3. Obter informações do vídeo")
            print("4. Sair")
            
            choice = input("\nOpção: ").strip()
            
            if choice == '1':
                url = input("URL do vídeo do YouTube: ").strip()
                if url:
                    quality = input("Qualidade (192k/128k/96k/64k) [192k]: ").strip() or '192k'
                    converter.download_and_convert(url, quality)
                else:
                    print("❌ URL inválida")
            
            elif choice == '2':
                print("Digite as URLs (uma por linha, linha vazia para finalizar):")
                urls = []
                while True:
                    url = input().strip()
                    if not url:
                        break
                    urls.append(url)
                
                if urls:
                    quality = input("Qualidade (192k/128k/96k/64k) [192k]: ").strip() or '192k'
                    converter.batch_convert(urls, quality)
                else:
                    print("❌ Nenhuma URL fornecida")
            
            elif choice == '3':
                url = input("URL do vídeo do YouTube: ").strip()
                if url:
                    info = converter.get_video_info(url)
                    if info:
                        print(f"\n📹 Informações do vídeo:")
                        print(f"Título: {info['title']}")
                        print(f"Duração: {info['duration']} segundos")
                        print(f"Uploader: {info['uploader']}")
                        print(f"Visualizações: {info['view_count']:,}")
                        print(f"Curtidas: {info['like_count']:,}")
                        print(f"Descrição: {info['description']}")
                    else:
                        print("❌ Não foi possível obter informações")
                else:
                    print("❌ URL inválida")
            
            elif choice == '4':
                print("👋 Até logo!")
                break
            
            else:
                print("❌ Opção inválida")


if __name__ == "__main__":
    main() 