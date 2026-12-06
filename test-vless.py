import subprocess,json,sqlite3,tempfile,os,time
c=sqlite3.connect('/etc/x-ui/x-ui.db'); uid=c.execute("select uuid from clients where email='personal-vpn'").fetchone()[0]; port=c.execute('select port from inbounds where id=1').fetchone()[0]; c.close()
conf={'inbounds':[{'listen':'127.0.0.1','port':18081,'protocol':'socks','settings':{}}],'outbounds':[{'protocol':'vless','settings':{'vnext':[{'address':'127.0.0.1','port':port,'users':[{'id':uid,'encryption':'none','flow':'xtls-rprx-vision'}]}]},'streamSettings':{'network':'tcp','security':'tls','tlsSettings':{'serverName':'openverse.site','fingerprint':'firefox'}}}]}
f=tempfile.NamedTemporaryFile(mode='w',suffix='.json',delete=False);json.dump(conf,f);f.close()
p=subprocess.Popen(['/usr/local/x-ui/bin/xray-linux-amd64','run','-c',f.name],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 time.sleep(1)
 subprocess.run(['curl','-f','-sS','--max-time','15','--socks5-hostname','127.0.0.1:18081','https://api.ipify.org','-w','\n'],check=True)
finally:p.terminate();p.wait();os.unlink(f.name)
