"""Finalize WebGL GLBs from the transfer branch and check every mesh."""
import json,struct,hashlib,subprocess as sp,sys,os,time,collections,math
from pathlib import Path
from array import array
def pack(g,b):
 h=json.dumps(g,separators=(',',':')).encode()
 h+=b' '*((-len(h))%4)
 return struct.pack('<5I',0x46546c67,2,28+len(h)+len(b),len(h),0x4e4f534a)+h+struct.pack('<II',len(b),0x004e4942)+b
def parse(raw):
 m,v,l,n,j=struct.unpack('<5I',raw[:20])
 assert m==0x46546c67 and v==2 and l==len(raw) and j==0x4e4f534a
 g=json.loads(raw[20:20+n]);b=memoryview(raw)[28+n:]
 assert len(g['buffers'])==1 and len(b)>=g['buffers'][0]['byteLength']
 assert not any(i.get('uri') for i in g['buffers']+g.get('images',[]))
 for i in g['bufferViews']:assert 0<=i.get('byteOffset',0)<=len(b)-i['byteLength']
 t=sum(g['accessors'][p.get('indices',p['attributes']['POSITION'])]['count']//3 for mesh in g['meshes'] for p in mesh['primitives'])
 assert t>0
 return g,b,t
def verify(b):
 g,buf,count=parse(b)
 for mesh in g['meshes']:
  for prim in mesh['primitives']:
   vertex=g['accessors'][prim['attributes']['POSITION']]
   assert vertex['count']>2 and vertex['type']=='VEC3'
   if 'indices' not in prim:continue
   a=g['accessors'][prim['indices']]
   view=g['bufferViews'][a['bufferView']]
   kind={5121:'B',5123:'H',5125:'I'}[a['componentType']]
   raw=array(kind)
   off=view.get('byteOffset',0)+a.get('byteOffset',0)
   length=a['count']*raw.itemsize
   assert length+a.get('byteOffset',0)<=view['byteLength']
   raw.frombytes(buf[off:off+length])
   assert len(raw)==a['count'] and max(raw)<vertex['count']
   if prim.get('mode',4)==4:
    assert len(raw)%3==0 and len(set(raw[:300]))>=3
 return count
def finish(b):
 g,buf,t=parse(b);out=bytearray();source={}
 for mesh in g['meshes']:
  for p in mesh['primitives']:
   if 'indices' not in p:continue
   a=g['accessors'][p['indices']];i=a['bufferView'];v=g['bufferViews'][i]
   if a['componentType']!=5123 or v['byteLength']!=8*a['count'] or a.get('byteOffset',0)!=0 or 'byteStride' in v:continue
   assert sum(t.get('bufferView')==i for t in g['accessors'])==1
   start=v.get('byteOffset',0);d=bytes(buf[start:start+v['byteLength']])
   assert not d[1::2].strip(b'\x00')
   original=d[::2];values=array('I');values.frombytes(original)
   assert len(values)==a['count'] and max(values)<g['accessors'][p['attributes']['POSITION']]['count']
   if max(values)<65535:
    slim=array('H',values)
    assert array('I',slim).tobytes()==original
    source[i]=slim.tobytes()
   else:
    source[i]=original;a['componentType']=5125
 if not source:
  assert verify(b)==t
  return b,t,False
 for i,v in enumerate(g['bufferViews']):
  start=v.get('byteOffset',0);d=source.get(i,buf[start:start+v['byteLength']])
  v.update(byteOffset=len(out),byteLength=len(d));out.extend(d);out.extend(b'\0'*((-len(out))%4))
 g['buffers'][0]['byteLength']=len(out)
 result=pack(g,out)
 assert verify(result)==t
 return result,t,True
def git(*args):sp.run(['git',*args],check=True)
def rev(name):return sp.check_output(['git','rev-parse',name],text=True).strip()
def digest(data):return hashlib.sha256(data).hexdigest()
def main():
 assert sys.byteorder=='little'
 rows=json.loads(Path('catalog.json').read_text()) if Path('catalog.json').is_file() else []
 done={r['id']for r in rows}
 def checkpoint():
  Path('catalog.json').write_text(json.dumps(rows,separators=(',',':')))
  Path('checksums.sha256').write_text(''.join(r['sha256']+'  '+r['path']+'\n' for r in rows))
  Path('report.json').write_text(json.dumps(dict(count=len(rows),size=sum(r['bytes']for r in rows),categories=collections.Counter(r['category'] for r in rows),previews=sum('thumb'in r for r in rows),sourceBytes=sum(r['sourceBytes']for r in rows)),indent=2))
  git('add','--all')
  if sp.call(['git','diff','--quiet','--cached']):
   git('commit','-q','-m',f'Publish {len(rows)} verified city GLBs with thumbnails')
   git('push','origin','HEAD:library')
 for attempt in range(22):
  git('fetch','--no-tags','origin','refs/heads/models')
  staging=rev('FETCH_HEAD')
  batch=sp.Popen(['git','cat-file','--batch'],stdin=sp.PIPE,stdout=sp.PIPE)
  def read(p):
   batch.stdin.write((staging+':'+p+'\n').encode());batch.stdin.flush()
   header=batch.stdout.readline().strip().split();assert len(header)==3,header
   d=batch.stdout.read(int(header[2]));assert batch.stdout.read(1)==b'\n'
   return d
  catalog=json.loads(read('catalog.json'));print('Fetched',len(catalog),'files from',staging)
  for x in catalog:
   if x['id'] in done:continue
   try:
    data=read(x['path']);assert digest(data)==x['sha256']
    out,t,changed=finish(data);assert t==x['triangles']
    x.update(bytes=len(out),sha256=digest(out))
    for tag,content in [('path',out),('thumb',read(x['thumb']))]:
     file=Path(x[tag]);assert not file.is_absolute() and '..' not in file.parts
     file.parent.mkdir(parents=True,exist_ok=True);file.write_bytes(content)
    rows.append(x);done.add(x['id'])
   except Exception as e:
    print('Skipping',x['id'],repr(e));continue
   if len(rows)%600==0:checkpoint()
  batch.stdin.close();batch.wait()
  checkpoint()
  if len(catalog)==3009 or (len(catalog)>=2990 and attempt>8):break
  time.sleep(35)
 print('Verified',len(rows),'models from',staging)
 assert len(set(r['sha256']for r in rows))==len(rows)
 sp.run(['sha256sum','--quiet','-c','checksums.sha256'],check=True)
if __name__=='__main__':main()
