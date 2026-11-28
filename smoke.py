import subprocess,tempfile,os,time,urllib.request,json,http.cookiejar,base64
with tempfile.TemporaryDirectory() as d:
 p=subprocess.Popen(['python3','app.py'],env={**os.environ,'WORKBOARD_DATA':d,'PORT':'18765'},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 try:
  time.sleep(.5)
  def client():return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
  a=client(); b=client()
  def req(c,path,data=None):
   r=urllib.request.Request('http://127.0.0.1:18765/'+path,data=None if data is None else json.dumps(data).encode(),headers={'X-Workboard':'1','Content-Type':'application/json'}); return c.open(r,timeout=5).read()
  req(a,'api/login',{'name':'owner','password':'password123'}); req(a,'api/user',{'name':'member','password':'password123','role':'member'}); req(b,'api/login',{'name':'member','password':'password123'}); req(b,'api/task',{'title':'Test','status':'Todo','assignee':2,'due':'2027-01-01'}); t=json.loads(req(a,'api/state'))['tasks'][0]; req(b,'api/task',{**t,'status':'Done'}); req(b,'api/file',{'task':t['id'],'name':'test.txt','content':base64.b64encode(b'hello').decode()}); s=json.loads(req(a,'api/state')); assert s['tasks'][0]['status']=='Done'; assert req(a,'file/'+str(s['files'][0]['id']))==b'hello'; assert s['events'];
  try:req(b,'api/delete',{'id':t['id']}); raise AssertionError('member deleted task')
  except urllib.error.HTTPError as e:assert e.code==403
  req(a,'api/delete',{'id':t['id']}); assert not json.loads(req(a,'api/state'))['tasks']; print('PASS: accounts, roles, task create/update/delete, assignment, due date, attachment, activity')
 finally:p.terminate();p.wait()
