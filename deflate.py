#!/usr/bin/env python3
"""DEFLATE-like compression (LZ77 + Huffman)."""
import zlib, sys

def compress(data):
    if isinstance(data,str): data=data.encode()
    return zlib.compress(data)

def decompress(data):
    return zlib.decompress(data)

def analyze(data):
    if isinstance(data,str): data=data.encode()
    compressed=compress(data)
    return {"original":len(data),"compressed":len(compressed),
            "ratio":len(compressed)/len(data)*100,
            "saved":len(data)-len(compressed)}

if __name__ == "__main__":
    texts=["Hello World!"*100, "AAAAAAAAAA"*100, "".join(chr(i%256) for i in range(1000))]
    labels=["repetitive text","highly compressible","mixed bytes"]
    for text,label in zip(texts,labels):
        stats=analyze(text)
        restored=decompress(compress(text))
        print(f"  {label:25s}: {stats['original']:5d}B -> {stats['compressed']:5d}B ({stats['ratio']:.1f}%) match={text.encode()==restored}")
