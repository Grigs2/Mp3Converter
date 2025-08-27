# 🎵 Conversor YouTube para MP3

Um conversor Python que baixa vídeos do YouTube e os converte para MP3 usando as bibliotecas `pytube` e `ffmpeg`.

## ✨ Funcionalidades

- 📥 Download de vídeos do YouTube
- 🎵 Conversão automática para MP3
- 🎚️ Controle de qualidade de áudio
- 📁 Conversão em lote
- 🖥️ Interface de linha de comando e interativa
- 🔍 Verificação automática de dependências

## 📋 Pré-requisitos

### 1. Python 3.7+
Certifique-se de ter Python 3.7 ou superior instalado.

### 2. FFmpeg
O FFmpeg é necessário para a conversão de áudio. Instale-o de acordo com seu sistema operacional:

#### Windows
1. Baixe o FFmpeg de [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)
2. Extraia os arquivos
3. Adicione a pasta `bin` ao PATH do sistema

#### macOS
```bash
brew install ffmpeg
```

#### Ubuntu/Debian
```bash
sudo apt update
sudo apt install ffmpeg
```

## 🚀 Instalação

1. **Clone ou baixe este projeto**
2. **Navegue para o diretório do projeto**
   ```bash
   cd Mp3Converter
   ```

3. **Crie um ambiente virtual (recomendado)**
   ```bash
   python -m venv .venv
   ```

4. **Ative o ambiente virtual**
   
   **Windows:**
   ```bash
   .venv\Scripts\activate
   ```
   
   **macOS/Linux:**
   ```bash
   source .venv/bin/activate
   ```

5. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Como usar

### Modo Interativo
Execute o script sem argumentos:
```bash
python youtube_to_mp3.py
```

### Modo Linha de Comando
```bash
# Converter um vídeo com qualidade padrão (mais alta)
python youtube_to_mp3.py "https://www.youtube.com/watch?v=VIDEO_ID"

# Converter com qualidade específica
python youtube_to_mp3.py "https://www.youtube.com/watch?v=VIDEO_ID" "192k"
```

### Qualidades Disponíveis
- `highest`: Melhor qualidade disponível (padrão)
- `lowest`: Menor qualidade disponível
- `192k`: 192 kbps
- `128k`: 128 kbps
- `96k`: 96 kbps

## 📁 Estrutura do Projeto

```
Mp3Converter/
├── youtube_to_mp3.py    # Script principal
├── requirements.txt      # Dependências Python
├── README.md            # Este arquivo
├── .venv/               # Ambiente virtual
└── downloads/           # Pasta onde os MP3s são salvos
```

## 🔧 Uso Programático

```python
from youtube_to_mp3 import YouTubeToMP3Converter

# Criar instância do conversor
converter = YouTubeToMP3Converter(output_dir="meus_mp3s")

# Converter um vídeo
result = converter.download_and_convert(
    "https://www.youtube.com/watch?v=VIDEO_ID",
    quality="highest"
)

# Conversão em lote
urls = [
    "https://www.youtube.com/watch?v=VIDEO1",
    "https://www.youtube.com/watch?v=VIDEO2"
]
converter.batch_convert(urls, quality="192k")
```

## ⚠️ Limitações e Considerações

- **Direitos autorais**: Respeite os direitos autorais dos vídeos
- **Termos de serviço**: Use de acordo com os termos do YouTube
- **Qualidade**: A qualidade final depende da qualidade original do vídeo
- **Tamanho**: Arquivos MP3 podem ser grandes dependendo da duração

## 🐛 Solução de Problemas

### Erro: "ffmpeg não encontrado"
- Instale o FFmpeg seguindo as instruções acima
- Verifique se está no PATH do sistema

### Erro: "pytube.exceptions.RegexMatchError"
- O pytube pode precisar de atualização
- Execute: `pip install --upgrade pytube`

### Erro de permissão
- Verifique se tem permissão para escrever no diretório de saída
- Execute como administrador se necessário

## 📝 Licença

Este projeto é para uso educacional e pessoal. Respeite os direitos autorais e termos de serviço.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir melhorias
- Enviar pull requests

## 📞 Suporte

Se encontrar problemas:
1. Verifique se o FFmpeg está instalado
2. Atualize as dependências: `pip install --upgrade -r requirements.txt`
3. Verifique se a URL do YouTube é válida
4. Consulte as seções de solução de problemas acima 