import argparse
import sys

import youtube_dl


def main():
    parser = argparse.ArgumentParser(description='Baixa vídeos a partir do link.')
    parser.add_argument('links', nargs='+', metavar='link', help='link do vídeo')
    args = parser.parse_args()

    with youtube_dl.YoutubeDL() as ydl:
        return ydl.download(args.links)


if __name__ == '__main__':
    sys.exit(main())
