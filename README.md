# download_in_yt

Exemplo mínimo de download de vídeos com Python e [yt-dlp](https://github.com/yt-dlp/yt-dlp).

## Requisitos

- Python 3.11 ou superior
- [ffmpeg](https://www.ffmpeg.org) (recomendado): junta vídeo e áudio quando eles vêm separados
- [Deno](https://deno.com) (recomendado): necessário para o suporte completo ao YouTube

## Instalação

```bash
pip install -U "yt-dlp[default]"
```

## Uso

Passe o link do vídeo entre aspas:

```bash
python download_yt.py "https://www.youtube.com/watch?v=ID_DO_VIDEO"
```

Para baixar mais de um vídeo, separe os links por espaço:

```bash
python download_yt.py "LINK_1" "LINK_2"
```

Os arquivos são salvos na pasta em que o comando foi executado.

##valendo um biluzitos
