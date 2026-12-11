"""Key v1 for the Flemming-Manteuffel cipher, 1716 (HStA Dresden Loc. 695/03).
Series 1 and the named codes: as on the 1925 key slip in the volume (frame 0005, 'Schlüssel zur Corresp. Flemmings mit
Manteuffel, erschlossen durch ... Feldman in Krakau 1925'). Series 2 (107-126): the slip gives 107-110 = a-d and 'u.s.w.';
the continuation e f g h i k l m n o p q r s t u (no j) is fixed from the training letter (frames 0390-0391: 70.126.108.117.115.122.126.111 = publique)."""
S1=[(1,10,''),(11,15,'a'),(16,18,'b'),(19,23,'c'),(24,27,'d'),(28,31,'e'),(32,35,'f'),(36,39,'g'),(40,43,'h'),(44,48,'i'),
    (49,51,'k'),(52,55,'l'),(56,59,'m'),(60,63,'n'),(64,67,'o'),(68,71,'p'),(72,75,'q'),(76,79,'r'),(80,83,'s'),(84,87,'t'),
    (88,92,'u'),(93,95,'v'),(97,100,'x')]
KEY={}
for a,b,v in S1:
    for n in range(a,b+1): KEY[n]=v
for i,ch in enumerate('abcdefghiklmnopqrstu'): KEY[107+i]=ch
CODES={154:'[les confédérés]',156:'[le Roi de Prusse]',158:'[Pologne]',197:'[la Reine]',198:'[Ilgen]'}
