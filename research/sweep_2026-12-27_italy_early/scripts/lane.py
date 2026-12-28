# one lane per host: every request holds a lock folder, released 2 s (or 3 s) after the answer
import os,time,contextlib
@contextlib.contextmanager
def lane(name,wait=2):
    d='lock_'+name
    while True:
        try: os.mkdir(d); break
        except FileExistsError:
            if time.time()-os.path.getmtime(d)>240: os.utime(d); break   # left behind by a stopped job
            time.sleep(.3)
    try: yield
    finally:
        time.sleep(wait)
        try: os.rmdir(d)
        except OSError: pass
