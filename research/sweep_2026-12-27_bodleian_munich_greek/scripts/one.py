# one request at a time to the Munich host, starts at least 2 s apart, shared by all scripts here (lock folder + time of the last start)
import os,sys,time,subprocess,random
def age():
    try: return time.time()-os.path.getmtime('last')
    except OSError: return 99
def curl(args,text=True):
    while True:
        if age()<2: time.sleep(random.uniform(.05,.25)); continue
        try: os.mkdir('lock')
        except (FileExistsError,PermissionError):
            try:
                if time.time()-os.path.getmtime('lock')>90: os.rmdir('lock')
            except OSError: pass
            time.sleep(random.uniform(.05,.25)); continue
        if age()>=2: break
        os.rmdir('lock')
    try:
        open('last','w').write('x')
        return subprocess.run(['curl','-s','-L']+args,capture_output=True,text=text)
    finally:
        try: os.rmdir('lock')
        except OSError: pass
        time.sleep(.2)
        while os.path.exists('hold') and 'mpg' not in sys.argv[0]: time.sleep(1)   # the long jobs wait while a file "hold" exists
