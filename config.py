#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Arquivo de configuração para o Conversor YouTube para MP3
"""

# Configurações gerais
DEFAULT_OUTPUT_DIR = "downloads"
DEFAULT_QUALITY = "highest"
DEFAULT_BITRATE = "192k"
DEFAULT_SAMPLE_RATE = "44100"

# Configurações de áudio
AUDIO_SETTINGS = {
    "mp3": {
        "codec": "libmp3lame",
        "bitrate": "192k",
        "sample_rate": "44100"
    },
    "aac": {
        "codec": "aac",
        "bitrate": "192k",
        "sample_rate": "44100"
    },
    "ogg": {
        "codec": "libvorbis",
        "bitrate": "192k",
        "sample_rate": "44100"
    }
}

# Configurações de qualidade
QUALITY_PRESETS = {
    "highest": "320k",
    "alta": "320k",
    "320k": "320k",
    "256k": "256k",
    "192k": "192k",
    "media": "192k",
    "128k": "128k",
    "baixa": "128k",
    "96k": "96k",
    "64k": "64k",
    "lowest": "64k"
}

def normalize_quality(quality_str):
    """Converte um nome de qualidade ou bitrate em um bitrate válido para FFmpeg (ex: '192k')"""
    if not quality_str:
        return "192k"
    q_clean = str(quality_str).strip().lower()
    if q_clean in QUALITY_PRESETS:
        return QUALITY_PRESETS[q_clean]
    if q_clean.isdigit():
        return f"{q_clean}k"
    return "192k"


# Configurações de FFmpeg
FFMPEG_OPTIONS = {
    "overwrite": True,  # Sobrescrever arquivos existentes
    "quiet": False,     # Mostrar saída do FFmpeg
    "progress": True    # Mostrar barra de progresso
}

# Configurações de download
DOWNLOAD_SETTINGS = {
    "chunk_size": 1024 * 1024,  # 1MB por chunk
    "max_retries": 3,
    "timeout": 30
}

# Configurações de interface
UI_SETTINGS = {
    "show_progress": True,
    "show_emojis": True,
    "language": "pt_BR"
}

# Configurações de validação
VALIDATION_SETTINGS = {
    "check_file_size": True,
    "min_file_size": 1024,  # 1KB mínimo
    "allowed_extensions": [".mp3", ".aac", ".ogg", ".wav"]
}

# Configurações de log
LOG_SETTINGS = {
    "enable_logging": True,
    "log_level": "INFO",
    "log_file": "converter.log",
    "max_log_size": 10 * 1024 * 1024,  # 10MB
    "backup_count": 5
}

# Configurações de cache
CACHE_SETTINGS = {
    "enable_cache": True,
    "cache_dir": ".cache",
    "max_cache_size": 100 * 1024 * 1024,  # 100MB
    "cache_expiry": 24 * 60 * 60  # 24 horas
}

# Configurações de rede
NETWORK_SETTINGS = {
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "max_connections": 5,
    "connection_timeout": 10,
    "read_timeout": 30
}

# Configurações de segurança
SECURITY_SETTINGS = {
    "allow_http": False,
    "verify_ssl": True,
    "max_file_size": 500 * 1024 * 1024,  # 500MB
    "allowed_domains": ["youtube.com", "youtu.be", "www.youtube.com"]
}

# Configurações de performance
PERFORMANCE_SETTINGS = {
    "max_concurrent_downloads": 3,
    "use_threading": True,
    "buffer_size": 8192
}

# Configurações de notificação
NOTIFICATION_SETTINGS = {
    "enable_notifications": True,
    "sound_notification": True,
    "desktop_notification": True
}

# Configurações de backup
BACKUP_SETTINGS = {
    "enable_backup": True,
    "backup_dir": "backups",
    "max_backups": 10,
    "backup_interval": 7 * 24 * 60 * 60  # 7 dias
}

# Configurações de limpeza
CLEANUP_SETTINGS = {
    "auto_cleanup": True,
    "cleanup_interval": 24 * 60 * 60,  # 24 horas
    "remove_temp_files": True,
    "remove_failed_downloads": False
}

# Configurações de idioma
LANGUAGE_STRINGS = {
    "pt_BR": {
        "downloading": "Baixando",
        "converting": "Convertendo",
        "completed": "Concluído",
        "error": "Erro",
        "success": "Sucesso",
        "failed": "Falhou"
    },
    "en_US": {
        "downloading": "Downloading",
        "converting": "Converting",
        "completed": "Completed",
        "error": "Error",
        "success": "Success",
        "failed": "Failed"
    }
}

# Função para obter configuração
def get_config(key, default=None):
    """
    Obtém uma configuração específica
    
    Args:
        key (str): Chave da configuração
        default: Valor padrão se a chave não existir
    
    Returns:
        Valor da configuração ou valor padrão
    """
    # Busca recursivamente nas configurações aninhadas
    keys = key.split('.')
    value = globals()
    
    try:
        for k in keys:
            value = value[k]
        return value
    except (KeyError, TypeError):
        return default

# Função para definir configuração
def set_config(key, value):
    """
    Define uma configuração específica
    
    Args:
        key (str): Chave da configuração
        value: Valor a ser definido
    """
    # Implementação básica - em uma versão mais avançada,
    # isso poderia salvar em um arquivo de configuração
    globals()[key] = value

# Função para validar configurações
def validate_config():
    """
    Valida todas as configurações
    
    Returns:
        dict: Dicionário com erros encontrados
    """
    errors = {}
    
    # Validações básicas
    if not isinstance(DEFAULT_QUALITY, str):
        errors['DEFAULT_QUALITY'] = "Deve ser uma string"
    
    if not isinstance(DEFAULT_BITRATE, str):
        errors['DEFAULT_BITRATE'] = "Deve ser uma string"
    
    if DEFAULT_SAMPLE_RATE not in ["22050", "44100", "48000"]:
        errors['DEFAULT_SAMPLE_RATE'] = "Deve ser 22050, 44100 ou 48000"
    
    return errors

# Função para obter configurações como dicionário
def get_all_config():
    """
    Retorna todas as configurações como um dicionário
    
    Returns:
        dict: Todas as configurações
    """
    config = {}
    
    # Filtra apenas variáveis de configuração (não funções)
    for key, value in globals().items():
        if key.isupper() and not callable(value):
            config[key] = value
    
    return config

# Função para aplicar configurações padrão
def apply_default_config():
    """Aplica configurações padrão se não estiverem definidas"""
    global DEFAULT_OUTPUT_DIR, DEFAULT_QUALITY
    
    if not DEFAULT_OUTPUT_DIR:
        DEFAULT_OUTPUT_DIR = "downloads"
    
    if not DEFAULT_QUALITY:
        DEFAULT_QUALITY = "highest"

# Aplica configurações padrão ao importar
apply_default_config()

if __name__ == "__main__":
    # Testa as configurações
    print("🔧 Testando configurações...")
    
    errors = validate_config()
    if errors:
        print("❌ Erros encontrados:")
        for key, error in errors.items():
            print(f"   {key}: {error}")
    else:
        print("✅ Todas as configurações são válidas")
    
    print(f"\n📁 Diretório padrão: {get_config('DEFAULT_OUTPUT_DIR')}")
    print(f"🎵 Qualidade padrão: {get_config('DEFAULT_QUALITY')}")
    print(f"🔊 Bitrate padrão: {get_config('DEFAULT_BITRATE')}") 