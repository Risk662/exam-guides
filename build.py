"""Run after any change to the files: refreshes the version in sw.js so phones fetch the update."""
import hashlib,json,pathlib
d=pathlib.Path(__file__).resolve().parent;skip={'sw.js','build.py','README.md'}
f=sorted(str(p.relative_to(d)) for p in d.rglob('*') if p.is_file() and p.name not in skip and not any(x.startswith('.') for x in p.relative_to(d).parts))
v=hashlib.sha256(b''.join(n.encode()+(d/n).read_bytes() for n in f)).hexdigest()[:10]
(d/'sw.js').write_text('const V='+json.dumps('guides-'+v)+',F='+json.dumps(['./']+f)+''';
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('guides-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
e.respondWith(caches.open(V).then(c=>c.match(e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)))});
''')
print(v,len(f))
