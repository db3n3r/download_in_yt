import argparse
import sys

import yt_dlp


def main():
    parser = argparse.ArgumentParser(description='Baixa vídeos a partir do link.')
    parser.add_argument('links', nargs='+', metavar='link', help='link do vídeo')
    args = parser.parse_args()

    with yt_dlp.YoutubeDL() as ydl:
        return ydl.download(args.links)


if __name__ == '__main__':
    sys.exit(main())
