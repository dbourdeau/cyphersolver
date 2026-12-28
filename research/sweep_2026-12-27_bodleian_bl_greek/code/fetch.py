"""fetch.py URL OUTFILE: one GET at a time, at least 5 s after the previous one (a lock file beside this script).
Exit 0 = saved; 1 = other error; 2 = the host answered 401, 403 or 429 (STOPPED: do not retry, note it)."""
import sys, os, time, fcntl, urllib.request, urllib.error
url, out = sys.argv[1:3]
lock = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.fetch.lock')
with open(lock, 'a+') as f:
    fcntl.flock(f, fcntl.LOCK_EX)
    f.seek(0); last = float(f.read() or 0)
    wait = 5 - (time.time() - last)
    if wait > 0: time.sleep(wait)
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'cyphersolver-sweep/1.0 (historical research; paced, one request at a time)'})
        data = urllib.request.urlopen(req, timeout=120).read()
        os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        open(out, 'wb').write(data); rc = 0
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, url); rc = 2 if e.code in (401, 403, 429) else 1
        if rc == 2: print('STOPPED')
    except Exception as e:
        print('ERROR', e, url); rc = 1
    f.seek(0); f.truncate(); f.write(str(time.time())); f.flush()
sys.exit(rc)
