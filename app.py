import os, sqlite3, secrets, hashlib, json, time, re
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse
from datetime import date
ROOT=Path(__file__).parent; DATA=Path(os.environ.get('WORKBOARD_DATA',ROOT/'data')); DATA.mkdir(exist_ok=True,parents=True)
def db():
 c=sqlite3.connect(DATA/'board.db',timeout=10); c.row_factory=sqlite3.Row; c.execute('PRAGMA foreign_keys=ON'); return c
with db() as c:
 c.executescript('''CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,name TEXT UNIQUE COLLATE NOCASE,password TEXT,role TEXT); CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY,uid INTEGER REFERENCES users(id)); CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY,title TEXT,description TEXT,status TEXT,assignee INTEGER REFERENCES users(id),due TEXT); CREATE TABLE IF NOT EXISTS files(id INTEGER PRIMARY KEY,task INTEGER REFERENCES tasks(id) ON DELETE CASCADE,name TEXT,content BLOB); CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY,message TEXT);''')
def password(p,s=None):
 s=s or secrets.token_hex(16); return s+':'+hashlib.pbkdf2_hmac('sha256',p.encode(),bytes.fromhex(s),300000).hex()
class H(BaseHTTPRequestHandler):
 def reply(self,obj,status=200,cookie=None):
  b=json.dumps(obj).encode(); self.send_response(status); self.send_header('Content-Type','application/json'); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff');
  if cookie:self.send_header('Set-Cookie',cookie)
  self.end_headers(); self.wfile.write(b)
 def do_GET(self): self.handle_request('GET')
 def do_POST(self): self.handle_request('POST')
 def handle_request(self,method):
  try: self.route(method)
  except (ValueError,KeyError,TypeError,sqlite3.IntegrityError) as e: self.reply({'error':str(e)},400)
  except (BrokenPipeError,ConnectionResetError): pass
 def route(self,method):
  path=urlparse(self.path).path
  if path=='/':
   b=(ROOT/'index.html').read_bytes(); self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(b); return
  token=next((x.strip()[3:] for x in self.headers.get('Cookie','').split(';') if x.strip().startswith('wb=')), '')
  with db() as c:
   u=c.execute('SELECT users.id,name,role FROM users JOIN sessions ON users.id=uid WHERE token=?',(token,)).fetchone()
   if method=='POST':
    if self.headers.get('X-Workboard')!='1': return self.reply({'error':'Invalid request'},403)
    n=int(self.headers.get('Content-Length','0')); 
    if n>7500000:return self.reply({'error':'File too large'},413)
    d=json.loads(self.rfile.read(n) or b'{}')
   if path=='/api/login' and method=='POST':
    name=d['name'].strip(); p=d['password']; row=c.execute('SELECT * FROM users WHERE name=?',(name,)).fetchone()
    if not row and not c.execute('SELECT 1 FROM users').fetchone():
     if os.environ.get('RENDER') == 'true':
      admin_name = os.environ.get('ADMIN_USERNAME', '')
      admin_pass = os.environ.get('ADMIN_PASSWORD', '')
      if not admin_name or not admin_pass or name != admin_name or not secrets.compare_digest(p, admin_pass):
       return self.reply({'error':'Administrator setup restricted'},403)

     if not 2<=len(name)<=50 or len(p)<8:raise ValueError('Name 2–50 characters; password at least 8 characters')
     c.execute('INSERT INTO users(name,password,role) VALUES(?,?,?)',(name,password(p),'admin')); row=c.execute('SELECT * FROM users WHERE name=?',(name,)).fetchone()
    if not row or not secrets.compare_digest(row['password'],password(p,row['password'].split(':')[0])):return self.reply({'error':'Invalid credentials'},401)
    t=secrets.token_hex(32); c.execute('INSERT INTO sessions VALUES(?,?)',(t,row['id'])); c.commit(); return self.reply({'ok':True},cookie='wb='+t+'; HttpOnly; SameSite=Strict; Path=/' + ('; Secure' if os.environ.get('RENDER') == 'true' else ''))
   if not u:return self.reply({'error':'Sign in required'},401)
   if path=='/api/state' and method=='GET':return self.reply({'me':dict(u),'users':[dict(x) for x in c.execute('SELECT id,name,role FROM users')],'tasks':[dict(x) for x in c.execute('SELECT * FROM tasks')],'files':[dict(x) for x in c.execute('SELECT id,task,name FROM files')],'events':[dict(x) for x in c.execute('SELECT * FROM events ORDER BY id DESC LIMIT 30')]})
   if path=='/api/events' and method=='GET':
    last=c.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]; self.send_response(200); self.send_header('Content-Type','text/event-stream'); self.send_header('Cache-Control','no-cache'); self.end_headers(); self.wfile.write(b'data: refresh\n\n'); self.wfile.flush()
    for _ in range(60):
     time.sleep(1)
     with db() as q: now=q.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]; valid=q.execute('SELECT 1 FROM sessions WHERE token=?',(token,)).fetchone()
     if not valid:return
     if now!=last:self.wfile.write(b'data: refresh\n\n'); last=now
     else:self.wfile.write(b': heartbeat\n\n')
     self.wfile.flush()
    return
   if path.startswith('/file/') and method=='GET':
    f=c.execute('SELECT * FROM files WHERE id=?',(int(path.split('/')[-1]),)).fetchone()
    if not f:return self.reply({'error':'Not found'},404)
    self.send_response(200); self.send_header('Content-Type','application/octet-stream'); self.send_header('Content-Disposition','attachment; filename="'+re.sub(r'[^a-zA-Z0-9._-]','_',f['name'])+'"'); self.send_header('X-Content-Type-Options','nosniff'); self.end_headers(); self.wfile.write(f['content']); return
   if method!='POST':return self.reply({'error':'Not found'},404)
   if path=='/api/logout':c.execute('DELETE FROM sessions WHERE token=?',(token,)); c.commit(); return self.reply({'ok':True},cookie='wb=; Max-Age=0; Path=/')
   if path=='/api/user':
    if u['role']!='admin':return self.reply({'error':'Admin only'},403)
    name=d['name'].strip(); p=d['password']; role=d['role'];
    if not 2<=len(name)<=50 or len(p)<8 or role not in ('admin','member'):raise ValueError('Invalid account details')
    c.execute('INSERT INTO users(name,password,role) VALUES(?,?,?)',(name,password(p),role)); msg='added '+name
   elif path=='/api/task':
    title=d['title'].strip(); desc=d.get('description',''); status=d['status']; due=d.get('due',''); a=d.get('assignee') or None
    if not 1<=len(title)<=120 or len(desc)>4000 or status not in ('Todo','Doing','Done'):raise ValueError('Invalid task')
    if due:date.fromisoformat(due)
    if d.get('id'):
     if not c.execute('UPDATE tasks SET title=?,description=?,status=?,assignee=?,due=? WHERE id=?',(title,desc,status,a,due,d['id'])).rowcount:raise ValueError('Task not found')
    else:c.execute('INSERT INTO tasks(title,description,status,assignee,due) VALUES(?,?,?,?,?)',(title,desc,status,a,due))
    msg='saved '+title
   elif path=='/api/delete':
    if u['role']!='admin':return self.reply({'error':'Admin only'},403)
    c.execute('DELETE FROM tasks WHERE id=?',(d['id'],)); msg='deleted a task'
   elif path=='/api/file':
    import base64
    b=base64.b64decode(d['content'],validate=True); name=d['name'];
    if not name or len(name)>200 or len(b)>5*1024*1024:raise ValueError('Attachment limit: 5 MB')
    c.execute('INSERT INTO files(task,name,content) VALUES(?,?,?)',(d['task'],name,b)); msg='attached '+name
   else:return self.reply({'error':'Not found'},404)
   c.execute('INSERT INTO events(message) VALUES(?)',(u['name']+' '+msg,)); c.commit(); self.reply({'ok':True})
if __name__=='__main__':ThreadingHTTPServer((os.environ.get('HOST','127.0.0.1'),int(os.environ.get('PORT','8000'))),H).serve_forever()
