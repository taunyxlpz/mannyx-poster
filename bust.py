# Give every release file a never-uploaded content hash without changing what it shows.
import os, sys, struct, zlib, io
D, TOK = sys.argv[1], sys.argv[2]
def webp(b):
    assert b[:4]==b'RIFF' and b[8:12]==b'WEBP'
    chunks=b[12:]; kind=chunks[:4]
    xmp=('<x:xmpmeta xmlns:x="adobe:ns:meta/"><!-- %s --></x:xmpmeta>'%TOK).encode()
    if len(xmp)%2: xmp+=b' '
    xchunk=b'XMP '+struct.pack('<I',len(xmp))+xmp
    if kind==b'VP8X':
        flags=chunks[8]|0x04
        body=chunks[:8]+bytes([flags])+chunks[9:]+xchunk
    else:
        from PIL import Image
        w,h=Image.open(io.BytesIO(b)).size
        alpha=0x10 if kind==b'VP8L' and False else 0
        vp8x=b'VP8X'+struct.pack('<I',10)+bytes([0x04|alpha,0,0,0])+(w-1).to_bytes(3,'little')+(h-1).to_bytes(3,'little')
        body=vp8x+chunks+xchunk
    return b'RIFF'+struct.pack('<I',len(body)+4)+b'WEBP'+body
def avif(b): t=('build '+TOK).encode(); return b+struct.pack('>I',8+len(t))+b'free'+t
def woff2(b):
    assert b[:4]==b'wOF2'
    pad=(-len(b))%4; priv=('build '+TOK).encode(); priv+=b'\0'*((-len(priv))%4)
    off=len(b)+pad; out=bytearray(b+b'\0'*pad+priv)
    assert struct.unpack('>I',b[40:44])[0]==0 and struct.unpack('>I',b[44:48])[0]==0
    struct.pack_into('>I',out,8,len(out)); struct.pack_into('>I',out,40,off); struct.pack_into('>I',out,44,len(priv))
    return bytes(out)
def png(b):
    data=b'Comment\0build '+TOK.encode(); ch=struct.pack('>I',len(data))+b'tEXt'+data+struct.pack('>I',zlib.crc32(b'tEXt'+data)&0xffffffff)
    i=b.rfind(b'IEND')-4; return b[:i]+ch+b[i:]
def jpg(b):
    t=('build '+TOK).encode(); return b[:2]+b'\xff\xfe'+struct.pack('>H',len(t)+2)+t+b[2:]
for n in sorted(os.listdir(D)):
    p=os.path.join(D,n); b=open(p,'rb').read(); e=n.rsplit('.',1)[-1] if '.' in n else n
    if e=='html': b=b.replace(b'</html>',('<!-- build %s -->\n</html>'%TOK).encode(),1) if b'</html>' in b else b+('\n<!-- build %s -->\n'%TOK).encode()
    elif e=='xml': b=b+('<!-- build %s -->\n'%TOK).encode()
    elif e in ('txt','_headers'): b=b+('\n# build %s\n'%TOK).encode()
    elif e=='pdf': b=b+('\n%% build %s\n'%TOK).encode()
    elif e=='webp': b=webp(b)
    elif e=='avif': b=avif(b)
    elif e=='woff2': b=woff2(b)
    elif e=='png': b=png(b)
    elif e=='jpg': b=jpg(b)
    else: print('UNCHANGED',n); continue
    open(p,'wb').write(b)
print('done')
