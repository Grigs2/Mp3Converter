#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversor de YouTube para MP3
Usa pytube para baixar vídeos e ffmpeg para conversão
"""

import os
import sys
import subprocess
import re
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import pytube
from tqdm import tqdm
import requests


class YouTubeToMP3Converter:
    def __init__(self, output_dir="downloads"):
        """
        Inicializa o conversor
        
        Args:
            output_dir (str): Diretório onde os arquivos serão salvos
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # Verifica se o ffmpeg está instalado
        self._check_ffmpeg()
    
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
    
    def _extract_video_id(self, url):
        """Extrai o ID do vídeo da URL do YouTube"""
        parsed_url = urlparse(url)
        
        if parsed_url.hostname in ['www.youtube.com', 'youtube.com']:
            if parsed_url.path == '/watch':
                return parse_qs(parsed_url.query)['v'][0]
        elif parsed_url.hostname == 'youtu.be':
            return parsed_url.path[1:]
        
        raise ValueError("URL do YouTube inválida")
    
    def _sanitize_filename(self, filename):
        """Remove caracteres inválidos do nome do arquivo"""
        # Remove caracteres inválidos para nomes de arquivo
        filename = re.sub(r'[<>:"/\\|?*]', '', filename)
        # Remove espaços extras e substitui por underscore
        filename = re.sub(r'\s+', '_', filename)
        return filename
    
    def download_and_convert(self, url, quality='highest'):
        """
        Baixa um vídeo do YouTube e converte para MP3
        
        Args:
            url (str): URL do vídeo do YouTube
            quality (str): Qualidade do vídeo ('highest', 'lowest', '720p', '480p', etc.)
        
        Returns:
            str: Caminho do arquivo MP3 convertido
        """
        try:
            print(f"🎬 Baixando vídeo: {url}")
            
            # Cria objeto YouTube
            yt = pytube.YouTube(url)
            
            # Obtém informações do vídeo
            print(f"📹 Título: {yt.title}")
            print(f"⏱️  Duração: {yt.length} segundos")
            
            # Seleciona o stream de áudio
            if quality == 'highest':
                audio_stream = yt.streams.filter(only_audio=True).order_by('abr').desc().first()
            elif quality == 'lowest':
                audio_stream = yt.streams.filter(only_audio=True).order_by('abr').asc().first()
            else:
                # Busca por qualidade específica
                audio_stream = yt.streams.filter(only_audio=True, abr=quality).first()
                if not audio_stream:
                    print(f"⚠️  Qualidade {quality} não encontrada, usando a mais alta disponível")
                    audio_stream = yt.streams.filter(only_audio=True).order_by('abr').desc().first()
            
            if not audio_stream:
                raise Exception("Nenhum stream de áudio encontrado")
            
            print(f"🎵 Qualidade do áudio: {audio_stream.abr}")
            
            # Sanitiza o nome do arquivo
            safe_title = self._sanitize_filename(yt.title)
            temp_file = self.output_dir / f"{safe_title}_temp.{audio_stream.subtype}"
            output_file = self.output_dir / f"{safe_title}.mp3"
            
            # Baixa o arquivo
            print("⬇️  Baixando arquivo...")
            audio_stream.download(output_path=self.output_dir, filename=temp_file.name)
            
            # Converte para MP3 usando ffmpeg
            print("🔄 Convertendo para MP3...")
            self._convert_to_mp3(temp_file, output_file)
            
            # Remove arquivo temporário
            temp_file.unlink()
            
            print(f"✅ Conversão concluída: {output_file}")
            return str(output_file)
            
        except Exception as e:
            print(f"❌ Erro: {str(e)}")
            return None
    
    def _convert_to_mp3(self, input_file, output_file):
        """
        Converte arquivo para MP3 usando ffmpeg
        
        Args:
            input_file (Path): Arquivo de entrada
            output_file (Path): Arquivo de saída MP3
        """
        cmd = [
            'ffmpeg',
            '-i', str(input_file),
            '-vn',  # Sem vídeo
            '-acodec', 'libmp3lame',  # Codec MP3
            '-ab', '192k',  # Bitrate 192kbps
            '-ar', '44100',  # Sample rate 44.1kHz
            '-y',  # Sobrescrever arquivo existente
            str(output_file)
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            if result.returncode != 0:
                raise Exception(f"ffmpeg falhou: {result.stderr}")
        except subprocess.CalledProcessError as e:
            raise Exception(f"Erro na conversão: {e.stderr}")
    
    def batch_convert(self, urls, quality='highest'):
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


def main():
    """Função principal"""
    print("🎵 Conversor YouTube para MP3")
    print("=" * 40)
    
    # Verifica argumentos da linha de comando
    if len(sys.argv) > 1:
        url = sys.argv[1]
        quality = sys.argv[2] if len(sys.argv) > 2 else 'highest'
        
        converter = YouTubeToMP3Converter()
        converter.download_and_convert(url, quality)
    else:
        # Modo interativo
        converter = YouTubeToMP3Converter()
        
        while True:
            print("\nEscolha uma opção:")
            print("1. Converter um vídeo")
            print("2. Conversão em lote")
            print("3. Sair")
            
            choice = input("\nOpção: ").strip()
            
            if choice == '1':
                url = input("URL do vídeo do YouTube: ").strip()
                if url:
                    quality = input("Qualidade (highest/lowest/192k/128k) [highest]: ").strip() or 'highest'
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
                    quality = input("Qualidade (highest/lowest/192k/128k) [highest]: ").strip() or 'highest'
                    converter.batch_convert(urls, quality)
                else:
                    print("❌ Nenhuma URL fornecida")
            
            elif choice == '3':
                print("👋 Até logo!")
                break
            
            else:
                print("❌ Opção inválida")


if __name__ == "__main__":
    main() 