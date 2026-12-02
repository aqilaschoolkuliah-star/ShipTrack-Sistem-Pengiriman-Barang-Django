from pathlib import Path
import secrets
p=Path(__file__).resolve().parent/'.env'
if not p.exists(): p.write_text('DEBUG=True\nALLOWED_HOSTS=127.0.0.1,localhost\nSECRET_KEY='+secrets.token_urlsafe(64)+'\n',encoding='utf-8')
else:
    s=p.read_text(encoding='utf-8')
    if 'SECRET_KEY=' not in s: p.write_text(s.rstrip()+'\nSECRET_KEY='+secrets.token_urlsafe(64)+'\n',encoding='utf-8')
    elif any(line.strip()=='SECRET_KEY=' for line in s.splitlines()): p.write_text('\n'.join('SECRET_KEY='+secrets.token_urlsafe(64) if line.strip()=='SECRET_KEY=' else line for line in s.splitlines())+'\n',encoding='utf-8')
