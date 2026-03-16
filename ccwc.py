#!/usr/bin/env python3

import argparse
import sys

def build_parser():
    parser = argparse.ArgumentParser(
        prog="./ccwc",
        description="WC Command-Line Utility - Python",
        epilog="Example: ./ccwc.py -c abc.txt"
        )
    parser.add_argument("filename", type=str, metavar='', nargs='?', help="File name (Omit to read from stdin)")

    # any combination of these arguments are allowed
    parser.add_argument("-c", action="store_true", help="Counts number of bytes")
    parser.add_argument("-l", action="store_true", help="Counts number of lines")
    parser.add_argument("-w", action="store_true", help="Counts number of words")
    parser.add_argument("-m", action="store_true", help="Counts number of characters")
    
    return parser


def count_bytes(content: bytes) -> int:
    return len(content)
    
def count_lines(content:bytes) -> int: 
    return content.count(b'\n')

def count_words(content:bytes) -> int: 
    return len(content.split())

def count_chars(content: bytes) -> int: 
    return len(content.decode('utf-8'))

COMMANDS = {
        "c": count_bytes, 
        "l": count_lines,
        'w': count_words,
        'm': count_chars
}

def main():
    parser = build_parser()
    args = parser.parse_args()

    label = ""
    if args.filename:
        with open(args.filename, 'rb') as f:
            content = f.read()
            label = args.filename
    else: 
        content = sys.stdin.buffer.read()

    selected = [flag for flag in ('c', 'l', 'w') if getattr(args, flag)]
    
    if not selected and not args.m: 
        selected = ['l', 'c', 'w']
    
    if args.m: 
        selected = [flag for flag in selected if flag != 'c']
        selected.append('m')

    result = []
    for flag in selected:
        handler = COMMANDS[flag]
        result.append(str(handler(content)))
    
    print(" ".join(result) + " " + label)
    
if __name__== '__main__':
    main()


