from pathlib import Path
import json,hashlib,zlib,zipfile,sys,shutil
here=Path(__file__).resolve().parent
root=here.parent
import argparse
args=argparse.ArgumentParser(description='Rebuild the v1.0 patch bundle from a private localization workspace')
args.add_argument('--workspace',type=Path,required=True,help='Contains original/ and output/{subtitle-outline,v0.9,v1.0}')
args.add_argument('--output',type=Path,required=True)
a=args.parse_args()
root=a.workspace.resolve()
a.output.parent.mkdir(exist_ok=True,parents=True)
out=root/'output/v1.0'
prev=root/'output/subtitle-outline'
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
old=read(prev/'build-report.json');new=read(out/'build-report.json')
manifest=read(prev/'source-files-sha256.json')
ref=read(out/'xiso-verification.json')
v09=root/'output/v0.9'
prior={p['path']:p for p in read(v09/'build-report.json')['files']}
apk=v09/'Integrated-QA2/code13/hakuX-Integrated-QA2-code13.apk'
digest=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(a.output,'x',zipfile.ZIP_DEFLATED,9) as z:
 with next(out.glob('*.iso')).open('rb') as f:
  assert hashlib.file_digest(f,'sha256').hexdigest()==ref['sha256']
  f.seek(65536);z.writestr('descriptor.bin',f.read(2048))
 oldfiles={k['path']:k for k in old['files']}
 assert prior.keys()<={row['path'] for row in new['files']}
 assert oldfiles.keys()<=set(row['path'] for row in new['files'])
 for i,row in enumerate(new['files']):
  key=row['path']; b=(out/'patch_files'/key).read_bytes()
  assert digest(b)==row['patched_sha256']
  for ver,p in [('jp',root/'original'/key),('v08',prev/'patch_files'/key),('v09',v09/'patch_files'/key)]:
   sources=oldfiles if ver=='v08' else prior
   if ver!='jp' and key not in sources:continue
   a=p.read_bytes()
   assert digest(a)==(row['original_sha256'] if ver=='jp' else sources[key]['patched_sha256'])
   delta=bytearray(b)
   for j in range(min(len(b),len(a))):delta[j]^=a[j]
   fn=f'deltas/{ver}-{i}.z'
   z.writestr(fn,zlib.compress(delta,9))
   if ver=='jp':row['delta']=fn
   else:row[ver]=dict(delta=fn,original_size=len(a),original_sha256=digest(a))
 data=dict(version='v1.0',source_files=manifest,patches=new['files'],target_sha256=ref['sha256'],target_size=ref['size'],v09_sha256=read(v09/'xiso-verification.json')['sha256'],v08_sha256='81d13c30379430e11d819f27441b63b2c9702247e2c3bd7096a69ab78a3cb7da',apk=apk.name,apk_sha256=digest(apk.read_bytes()))
 z.writestr('manifest.json',json.dumps(data,separators=(',',':')))
 z.write(apk,apk.name,compress_type=zipfile.ZIP_STORED)
 for f in sorted((here.parent/'docs/patcher-licenses').glob('*OFL.txt')):z.write(f,f.name)
 z.write(here.parent/'emulator/licenses/hakuX-GPL-3.0.txt','hakuX-COPYING.txt')
print(data['target_sha256'],len(data['patches']),data['apk_sha256'])
