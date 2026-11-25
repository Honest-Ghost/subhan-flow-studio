import sys,json,subprocess
o=subprocess.run([sys.executable,'-X','utf8','tools/flowb.py','status'],capture_output=True,text=True,encoding='utf-8').stdout
d=json.loads(o,strict=False)
for j in d['jobs'][-2:]:
    print(j['id'],j['status'],(j.get('error') or '')[:200],j.get('files'),j.get('credits'))
