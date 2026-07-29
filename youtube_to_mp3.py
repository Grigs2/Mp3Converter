#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversor de YouTube para MP3 (pytube engine)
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


class YouTubeToMP3Converter:
    def __init__(self, output_dir=DEFAULT_OUTPUT_DIR):
        """
        Inicializa o conversor
        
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
            print("  Windows: https://ffmpeg.org/download.html")
            print("  macOS: brew install ffmpeg")
            print("  Ubuntu/Debian: sudo apt install ffmpeg")
            sys.exit(1)
    
    def _extract_video_id(self, url):
        """Extrai o ID do vídeo da URL do YouTube"""
        parsed_url = urlparse(url)
        
        if parsed_url.hostname in ['www.youtube.com', 'youtube.com']:
            if parsed_url.path == '/watch':
                v_qs = parse_qs(parsed_url.query).get('v')
                if v_qs:
                    return v_qs[0]
        elif parsed_url.hostname == 'youtu.be':
            return parsed_url.path[1:]
        
        raise ValueError("URL do YouTube inválida")
    
    def _sanitize_filename(self, filename):
        """Remove caracteres inválidos do nome do arquivo"""
        filename = re.sub(r'[<>:"/\\|?*]', '', filename)
        filename = re.sub(r'\s+', '_', filename)
        return filename
    
    def download_and_convert(self, url, quality='192k'):
        """
        Baixa um vídeo do YouTube e converte para MP3
        
        Args:
            url (str): URL do vídeo do YouTube
            quality (str): Qualidade do áudio ('320k', '192k', '128k', etc.)
        
        Returns:
            str: Caminho do arquivo MP3 convertido
        """
        bitrate = normalize_quality(quality)
        temp_file = None
        try:
            print(f"\n🎬 Baixando vídeo (pytube): {url}")
            
            # Cria objeto YouTube
            yt = pytube.YouTube(url)
            
            print(f"📹 Título: {yt.title}")
            print(f"⏱️  Duração: {yt.length} segundos")
            
            # Seleciona o melhor stream de áudio
            audio_stream = yt.streams.filter(only_audio=True).order_by('abr').desc().first()
            if not audio_stream:
                # Tenta áudio e vídeo se não houver só áudio
                audio_stream = yt.streams.filter(progressive=True).order_by('resolution').desc().first()
            
            if not audio_stream:
                raise Exception("Nenhum stream de áudio encontrado")
            
            print(f"🎵 Qualidade de saída configurada: {bitrate} (Bitrate de origem: {getattr(audio_stream, 'abr', 'padrão')})")
            
            # Sanitiza o nome do arquivo
            safe_title = self._sanitize_filename(yt.title)
            temp_filename = f"{safe_title}_temp.{audio_stream.subtype or 'mp4'}"
            temp_file = self.output_dir / temp_filename
            output_file = self.output_dir / f"{safe_title}.mp3"
            
            print("⬇️  Baixando arquivo temporário de áudio...")
            downloaded_path = audio_stream.download(output_path=str(self.output_dir), filename=temp_filename)
            temp_file = Path(downloaded_path)
            
            print("🔄 Convertendo para MP3 via FFmpeg...")
            self._convert_to_mp3(temp_file, output_file, bitrate=bitrate)
            
            # Remove arquivo temporário
            if temp_file.exists():
                temp_file.unlink()
            
            print(f"✅ Conversão concluída: {output_file}")
            return str(output_file)
            
        except Exception as e:
            print(f"❌ Erro no pytube: {str(e)}")
            print("💡 Dica: A API do pytube pode estar limitada ou desatualizada pelo YouTube.")
            print("👉 Recomendamos utilizar a opção 1 (Conversor yt-dlp) no menu inicial.")
            if temp_file and temp_file.exists():
                try:
                    temp_file.unlink()
                except Exception:
                    pass
            return None
    
    def _convert_to_mp3(self, input_file, output_file, bitrate='192k'):
        """
        Converte arquivo para MP3 usando ffmpeg
        
        Args:
            input_file (Path): Arquivo de entrada
            output_file (Path): Arquivo de saída MP3
            bitrate (str): Bitrate do áudio (ex: '192k', '320k')
        """
        cmd = [
            'ffmpeg',
            '-i', str(input_file),
            '-vn',  # Sem vídeo
            '-acodec', 'libmp3lame',  # Codec MP3
            '-ab', bitrate,  # Bitrate
            '-ar', '44100',  # Sample rate 44.1kHz
            '-y',  # Sobrescrever arquivo existente
            str(output_file)
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            if result.returncode != 0:
                raise Exception(f"ffmpeg falhou: {result.stderr}")
        except subprocess.CalledProcessError as e:
            raise Exception(f"Erro na conversão FFmpeg: {e.stderr}")
    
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
    print("\n🎵 Conversor YouTube para MP3 (Engine: pytube)")
    print("⚠️  Nota: O pytube pode apresentar falhas devido a atualizações recentes do YouTube.")
    print("=" * 60)
    
    # Verifica argumentos da linha de comando
    if len(sys.argv) > 1:
        url = sys.argv[1]
        quality = sys.argv[2] if len(sys.argv) > 2 else '192k'
        
        converter = YouTubeToMP3Converter()
        converter.download_and_convert(url, quality)
        return
        
    converter = YouTubeToMP3Converter()
    
    while True:
        print("\nEscolha uma opção:")
        print("1. Converter um único vídeo")
        print("2. Conversão em lote (múltiplas URLs)")
        print("0. Sair / Voltar ao menu principal")
        
        choice = input("\nOpção: ").strip()
        
        if choice in ['0', 'sair', 's', 'exit']:
            print("👋 Até logo!")
            break
        
        elif choice == '1':
            url = input("\nCole a URL do vídeo (ou 0 para cancelar): ").strip()
            if not url or url == '0':
                print("⚠️ Operação cancelada.")
                continue
            
            quality = select_quality()
            if quality is None:
                print("⚠️ Operação cancelada.")
                continue
                
            converter.download_and_convert(url, quality)
        
        elif choice == '2':
            print("\nDigite as URLs dos vídeos (uma por linha). Digite 'FIM' ou pressione Enter em uma linha vazia para iniciar. (Ou '0' para cancelar):")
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
        
        else:
            print("❌ Opção inválida. Digite um número de 0 a 2.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️ Operação interrompida pelo usuário.")