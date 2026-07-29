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

# Garante suporte a UTF-8 no Windows Console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

try:
    from config import normalize_quality, DEFAULT_OUTPUT_DIR
except ImportError:
    DEFAULT_OUTPUT_DIR = "downloads"
    def normalize_quality(q):
        q_clean = str(q).strip().lower()
        mapping = {
            'highest': '320k', 'alta': '320k', '320k': '320k', '320': '320k',
            '256k': '256k', '256': '256k',
            '192k': '192k', '192': '192k', 'media': '192k',
            '128k': '128k', '128': '128k', 'baixa': '128k',
            '96k': '96k', '96': '96k',
            '64k': '64k', '64': '64k', 'lowest': '64k'
        }
        return mapping.get(q_clean, '192k')


class YouTubeToMP3ConverterYtdlp:
    def __init__(self, output_dir=DEFAULT_OUTPUT_DIR):
        """
        Inicializa o conversor usando yt-dlp
        
        Args:
            output_dir (str): Diretório onde os arquivos serão salvos
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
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
            print("  Windows: https://ffmpeg.org/download.html (ou instale com install_ffmpeg.bat)")
            print("  macOS: brew install ffmpeg")
            print("  Ubuntu/Debian: sudo apt install ffmpeg")
            sys.exit(1)
    
    def _sanitize_filename(self, filename):
        """Remove caracteres inválidos do nome do arquivo"""
        filename = re.sub(r'[<>:"/\\|?*]', '', filename)
        filename = re.sub(r'\s+', '_', filename)
        return filename
    
    def download_and_convert(self, url, quality='192k'):
        """
        Baixa um vídeo/playlist do YouTube e converte para MP3
        
        Args:
            url (str): URL do vídeo ou playlist do YouTube
            quality (str): Qualidade do áudio ('320k', '192k', '128k', etc.)
        
        Returns:
            str: Caminho do arquivo MP3 convertido ou True se playlist
        """
        try:
            bitrate = normalize_quality(quality)
            quality_num = bitrate.replace('k', '')
            
            print(f"\n🎬 Processando vídeo/playlist: {url}")
            print(f"🎵 Qualidade de saída configurada: {bitrate}")
            
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': str(self.output_dir / '%(title)s.%(ext)s'),
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': quality_num,
                }],
                'postprocessor_args': [
                    '-ar', '44100',
                    '-ac', '2',
                    '-b:a', bitrate
                ],
                'extractor_args': {
                    'youtube': {
                        'player_client': ['mweb', 'web', 'android', 'ios']
                    }
                },
                'writesubtitles': False,
                'writeautomaticsub': False,
                'ignoreerrors': True,
                'no_warnings': False,
                'quiet': False,
                'verbose': False
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                
                if not info:
                    raise Exception("Não foi possível obter informações do vídeo/playlist")
                
                # Se for playlist
                if 'entries' in info:
                    print(f"✅ Playlist baixada e convertida com sucesso!")
                    return True
                
                # Tentativa de obter o caminho exato do arquivo baixado
                if 'requested_downloads' in info and info['requested_downloads']:
                    filepath = info['requested_downloads'][0].get('filepath')
                    if filepath and os.path.exists(filepath):
                        print(f"✅ Conversão concluída: {filepath}")
                        return filepath
                
                # Fallback via prepare_filename
                prep_path = Path(ydl.prepare_filename(info))
                mp3_path = prep_path.with_suffix('.mp3')
                if mp3_path.exists():
                    print(f"✅ Conversão concluída: {mp3_path}")
                    return str(mp3_path)
                
                # Fallback final se o nome sofreu alguma modificação
                print(f"✅ Download finalizado na pasta: {self.output_dir.resolve()}")
                return str(self.output_dir)
                
        except Exception as e:
            print(f"❌ Erro na conversão: {str(e)}")
            return None
    
    def batch_convert(self, urls, quality='192k'):
        """
        Converte múltiplos vídeos em lote
        
        Args:
            urls (list): Lista de URLs do YouTube
            quality (str): Qualidade dos vídeos
        """
        print(f"\n🚀 Iniciando conversão em lote de {len(urls)} vídeo(s)")
        
        successful = 0
        failed = 0
        
        for i, url in enumerate(urls, 1):
            if not url.strip():
                continue
            print(f"\n--- Vídeo {i}/{len(urls)} ---")
            result = self.download_and_convert(url.strip(), quality)
            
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
            ydl_opts = {
                'quiet': True,
                'extractor_args': {
                    'youtube': {
                        'player_client': ['mweb', 'web', 'android', 'ios']
                    }
                }
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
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


def select_quality():
    """Interface para escolha de qualidade de áudio"""
    print("\n🎚️  Escolha a qualidade do MP3:")
    print("1. 320 kbps (Alta qualidade / 'highest')")
    print("2. 256 kbps (Muito Boa)")
    print("3. 192 kbps (Padrão / Recomendada)")
    print("4. 128 kbps (Média)")
    print("5. 96 kbps  (Baixa)")
    print("6. 64 kbps  (Muito Baixa / 'lowest')")
    print("0. Cancelar / Voltar")
    
    q_choice = input("\nQualidade [Padrão: 3]: ").strip()
    if q_choice == '0':
        return None
    elif q_choice == '1':
        return '320k'
    elif q_choice == '2':
        return '256k'
    elif q_choice == '3' or q_choice == '':
        return '192k'
    elif q_choice == '4':
        return '128k'
    elif q_choice == '5':
        return '96k'
    elif q_choice == '6':
        return '64k'
    else:
        return normalize_quality(q_choice)


def main():
    """Função principal"""
    print("\n🎵 Conversor YouTube para MP3 (Engine: yt-dlp)")
    print("=" * 50)
    
    # Verifica argumentos da linha de comando
    if len(sys.argv) > 1:
        url = sys.argv[1]
        quality = sys.argv[2] if len(sys.argv) > 2 else '192k'
        
        converter = YouTubeToMP3ConverterYtdlp()
        converter.download_and_convert(url, quality)
        return
        
    converter = YouTubeToMP3ConverterYtdlp()
    
    while True:
        print("\nEscolha uma opção:")
        print("1. Converter um único vídeo ou playlist")
        print("2. Conversão em lote (múltiplas URLs)")
        print("3. Obter informações do vídeo")
        print("0. Sair / Voltar ao menu principal")
        
        choice = input("\nOpção: ").strip()
        
        if choice in ['0', 'sair', 's', 'exit']:
            print("👋 Até logo!")
            break
        
        elif choice == '1':
            url = input("\nCole a URL do vídeo ou playlist (ou 0 para cancelar): ").strip()
            if not url or url == '0':
                print("⚠️ Operação cancelada.")
                continue
            
            quality = select_quality()
            if quality is None:
                print("⚠️ Operação cancelada.")
                continue
                
            converter.download_and_convert(url, quality)
        
        elif choice == '2':
            print("\nDigite as URLs dos vídeos (uma por linha). Digite 'FIM' ou pressione Enter em uma linha vazia para iniciar a conversão. (Ou '0' para cancelar):")
            urls = []
            while True:
                url = input("URL > ").strip()
                if url == '0' and not urls:
                    print("⚠️ Operação cancelada.")
                    break
                if not url or url.upper() == 'FIM':
                    break
                urls.append(url)
            
            if not urls:
                if url != '0':
                    print("❌ Nenhuma URL fornecida.")
                continue
            
            quality = select_quality()
            if quality is None:
                print("⚠️ Operação cancelada.")
                continue
                
            converter.batch_convert(urls, quality)
        
        elif choice == '3':
            url = input("\nURL do vídeo do YouTube (ou 0 para cancelar): ").strip()
            if not url or url == '0':
                print("⚠️ Operação cancelada.")
                continue
                
            info = converter.get_video_info(url)
            if info:
                print(f"\n📹 Informações do vídeo:")
                print(f"Título: {info['title']}")
                print(f"Duração: {info.get('duration', 'N/A')} segundos")
                print(f"Uploader: {info.get('uploader', 'N/A')}")
                if info.get('view_count') is not None:
                    print(f"Visualizações: {info['view_count']:,}")
                if info.get('like_count') is not None:
                    print(f"Curtidas: {info['like_count']:,}")
                print(f"Descrição: {info.get('description', '')}")
            else:
                print("❌ Não foi possível obter informações")
        
        else:
            print("❌ Opção inválida. Digite um número de 0 a 3.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️ Operação interrompida pelo usuário.")