src=open('py/fts.py',encoding='utf8').read(); exec(src[:src.index("if __name__")])
P="""undeciphered cryptogram
undeciphered cipher
unsolved cryptogram
unread cryptogram
cryptogram has not been deciphered
cryptogram which has not been
cipher which has not been deciphered
cipher has not been solved
cryptic colophon
colophon in cipher
colophon is in cipher
note in cipher
notes in cipher
gloss in cipher
glosses in cipher
name in cipher
inscription in cipher
undeciphered inscription in the margin
cryptic inscription in the manuscript
written in secret characters
in a secret alphabet
in an unknown alphabet
unidentified alphabet
unexplained letters
apparently in cipher
seems to be in cipher
perhaps a cryptogram
possibly a cryptogram
meaningless series of letters
unintelligible letters
cryptographic note
cryptographic colophon
cryptographic inscription
Geheimschrift nicht entziffert
nicht entzifferte Geheimschrift
unentzifferte Geheimschrift
Geheimschrift, die ich nicht
in unbekannter Geheimschrift
Federproben in Geheimschrift
Eintrag in Geheimschrift
Schreibervers in Geheimschrift
Unterschrift in Geheimschrift
Glossen in Geheimschrift
Zeile in Geheimschrift
Worte in Geheimschrift
in Geheimschrift geschrieben
unverständliche Buchstabenfolge
sinnlose Buchstabenreihe
nicht gelöstes Kryptogramm
ungelöstes Kryptogramm
Kryptogramm ungelöst
nicht enträtselt
unerklärte Buchstaben
cryptogramme non déchiffré
cryptogramme indéchiffrable
cryptogramme que je n'ai pu
que je n'ai pu déchiffrer
écriture secrète non déchiffrée
souscription cryptographique
note cryptographique
souscription en cryptographie
écrit en caractères secrets
alphabet secret inconnu
en écriture secrète
caractères cryptographiques
suite de lettres inintelligible
crittogramma non decifrato
crittogramma indecifrato
scrittura segreta non decifrata
nota crittografica
sottoscrizione crittografica
in caratteri segreti
in cifra non decifrata
litteris arcanis
litteris secretis scriptum
litteris cryptographicis
litterae cryptographicae
litteris ignotis
characteribus ignotis
characteribus arcanis
notis arcanis
notis secretis
notis cryptographicis
subscriptio cryptographica
cryptographice scripta
cryptographice scriptum
scriptura secreta
scriptura arcana
scriptura occulta
signis arcanis
signis cryptographicis
quae legere nescio
quas legere non potui
quid sibi velint nescio
quae non intellego
criptograma no descifrado
criptograma sin descifrar
en escritura secreta
notas criptográficas
suscripción criptográfica
geheimschrift niet ontcijferd
in geheimschrift geschreven""".split('\n')
if __name__=='__main__':
    R=[]
    for p in P:
        R+=[('',)+x for x in q(p,rows=8,maxp=8)]; json.dump(R,open('phr.json','w',encoding='utf8'),ensure_ascii=False)
    print(len(R))
