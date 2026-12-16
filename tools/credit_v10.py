"""Append the Korean localization as a native final CDT group before ENDLOGO."""
import struct,hashlib
def parse(d):
 assert d[:4]==b'#CDT'
 string=lambda q:d[q:].decode('utf-16le').split('\0')[0] if q else ''
 groups=[]
 for i in range(struct.unpack_from('<I',d,4)[0]):
  title,n,table=struct.unpack_from('<3I',d,8+i*12)
  groups.append((string(title),[tuple(string(p) for p in struct.unpack_from('<2I',d,table+8*j))for j in range(n)]))
 return groups
title='Localized into Korean by'
author='GiKakNo'
def credits(d):
 assert hashlib.sha256(d).hexdigest()=='379479c826cf139e9dbddcbe534986e84d874e04cf6be06b5bf86e590805724a'
 groups=parse(d)
 assert len(groups)==26 and groups[-1][0]=='Special Thanks'
 # Insert one group header. Keep all legacy name and role references, including shared strings.
 cut=8+12*len(groups)
 data=bytearray(d[:cut]+bytes(12)+d[cut:])
 struct.pack_into('<I',data,4,len(groups)+1)
 for i in range(len(groups)):
  k=8+12*i
  label,n,p=struct.unpack_from('<III',d,k)
  struct.pack_into('<III',data,k,label+12 if label else 0,n,p+12)
  for j in range(p,p+n*8,4):
   q=struct.unpack_from('<I',d,j)[0]
   if q:
    assert q>=0x600
    struct.pack_into('<I',data,j+12,q+12)
 if len(data)%4:data+=bytes(-len(data)%4)
 table=len(data)
 heading=table+8
 text=(title+'\0').encode('utf-16le')
 struct.pack_into('<III',data,cut,heading,1,table)
 data+=struct.pack('<2I',heading+len(text),0)+text+(author+'\0').encode('utf-16le')
 assert parse(data)==groups+[(title,[(author,'')])]
 return bytes(data)
