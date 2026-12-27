cd "$1"
while ! grep -q "done Mumadona" tt.log; do sleep 5; done
python py/ttbook.py tt e913dc0c36624275a661e15ffb0a918d:LorvaoB11:1-14,e8 c72e54ef34e74aceb8ded52aad827b37:LorvaoB5:1-12,e14 2fd9070a8fcf4fa1894cd02c45c85ccf:LorvaoB44:1-12,e14 f29d9d4fa0a34233b97cd1ce8bf3a6db:LorvaoB50:1-12,e12 1d73ab9965864342a0875a2195b6eea0:LorvaoB17:1-12,e12 fab15ac206874e899f9bae5179efb386:LorvaoB45:1-12,e12 49e6aa91ac404c3dbbb4fd1802b12fd8:LivroSanto:1-12,e12 01a74a532637460bad4cc3230f0bee17:JoaoTeotonio:1-12,e12 d414bd41841e4de88ab5d33ebcab45d0:LivroPreto:all > tt2.log 2>&1
