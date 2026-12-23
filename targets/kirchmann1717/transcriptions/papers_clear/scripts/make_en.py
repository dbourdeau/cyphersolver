"""make_en.py: writes the English translations (text below by Claude Opus 5.6) with a common header to pkg/letters/*_en.md"""
from pathlib import Path
O=Path(__file__).resolve().parent.parent/'pkg/letters'
def head(title,name,extra=''):
    return f"""# {title}: English translation

Translation of `{name}.md` by an AI agent (Claude Opus 5.6, 21 Dec 2026); no person has checked it. Clear text in plain type; the
passages in cipher in ⟦ ⟧. Holes are kept as in the French: `[?]` an unread cipher word; a word in square brackets inside ⟦ ⟧ is a hole
whose sense is supplied, not read. The marks for words one digit off and for words taken from a plain text of the time are not repeated
here (see the French). Names in cipher are given in English.{extra}

"""
D={}
D['N1']=head('Kirchmann ("131") to Manteuffel, The Hague, 3 January 1717 (N1)','N1',' The clerk uses the code for *Guerre* (war) also for *guère* (hardly); it is translated by the sense of each place.')+(Path(__file__).resolve().parent/'n1_en_text.txt').read_text(encoding='utf-8').rstrip('\n')+'\n'
D['G5b']=head('Manteuffel, Pro memoria for Loss, points 3 to 5, January 1717 (G5b)','G5b',' The first words continue point 3 on 0080R (paper G5).')+"""**0081L, right column**

⟦... to make himself master of the negotiation of peace⟧, and that it is only fair to ⟦forestall him⟧.

To take *ad referendum* whatever ⟦Görtz or some minister of France⟧ or anyone else may perhaps suggest to him on this subject, and to
let me know of it at once.

To push ⟦our plan concerning our claims⟧, above all when it is seen that there will be no ⟦concert to be made with Denmark⟧.

To ⟦put the Tsar on his honour⟧ in that quarter, by representing to him that we ⟦are his oldest and most faithful allies and the cause of⟧
all the advantages he has ⟦obtained; but⟧ that

**0081R, right column**

we are ⟦the worst off of all, our kingdom and our hereditary lands being equally ruined, and⟧ our own ⟦allies having cheated us of the⟧
one advantage that ought to have come to us from ⟦our treaties⟧.
"""
D['G2b_P41']=head('Manteuffel to Kirchmann ("131"), 5 January 1717, second and last part (G2b and P41)','G2b_P41',' The first words continue 0052R (paper G2), where the text says that Görtz might well be mistaken if he believes that we have no credit with the Tsar.')+"""**0053L**

⟦... with the Tsar⟧. Far from that, I believe that they ⟦will not bring it to an end without us⟧, and that they would have done well to
⟦bring us into the party from the first⟧. If it is true that they are ⟦in talks with the Tsar, perhaps he would have been found more tractable⟧.¹

In case the said negotiation is now on the table, it seems to me that it would be ⟦superfluous to mix the Emperor or France in it to
make the overture of it to us⟧, and that the shortest² way would be ⟦for it to be declared to the Tsar on the part of Sweden that they wished to
be reconciled with us too, and [that], after having come to an agreement with us underhand, they should charge the Tsar himself to make us the
proposal of it⟧.

**0056R**

I do not doubt that ⟦the declaration made at Vienna will be much relished there, if it is positive⟧, and that they have not added to it,
⟦as the ministry in Sweden was of the opinion⟧ some time ago, ⟦that the King of Sweden was quite willing that the Emperor should appear
at Brunswick as mediator, but not as head of the Empire. [Who], then, will be the plenipotentiary of the King of Sweden at the congress of
peace? I hope that it will be Baron Görtz⟧, although I am told today from ⟦Hamburg that he will go from France to Sweden⟧.

We shall leave nothing undone to ⟦make ourselves master of the negotiation at Brunswick, and I hardly doubt that we shall succeed in it, if
Baron Görtz seconds us there faithfully⟧. At least the ⟦ties that he believes we have with the courts of England and
Prussia will not hinder us in it,³ since they are not of a nature [to] make us de-⟧

**0058L**

⟦-pend on them more than our interest requires. How does Baron Görtz stand with the court of Cassel? It is always making
great stir to detach some of the allies.⟧ I judge by two reasons that it will be ⟦without the knowledge of Görtz⟧: the one, because I
am assured that he is not liked there personally, and that ⟦Sparr, who is there, hates him more than anyone⟧; the other, because ⟦the said court
does not seem to be of his⟧ opinion (supposing that he spoke true when he told you that ⟦the King of Sweden would not treat with the Court
of Prussia⟧), for it seems that it is working to ⟦detach principally the King of Prussia, although Hettler⁴ too has sounded the ground at the court of the Tsar.⁵
Baron Görtz knows that on our side⟧ we have never ⟦wished to take any other channel than his⟧, and that consequently we have always
refused to ⟦lend an ear to the insinuations of the Landgrave of Cassel⟧. We are still of the same mind, and the friend will be able to judge of
our sincerity by what I have just told you.

¹ The plain text of the time (0054R) has "peutêtre nous auroiton trouvé plus traitable" (perhaps we would have been found); the cipher has "lauroit on".
² The French has "et que le plus seroit", without the adjective; the plain text of the time (0054R) has "le plus court seroit".
³ So the plain text of the time (0055L: "ne nous en empecherons pas"); the verb is in the first person in both.
⁴ The plain text of the time (0055R) has "Stetteler".
⁵ The clerk struck the number 218, which makes a letter of the name code; the plain text of the time (0055R) has "Czaar".
"""
D['L68']=head('Manteuffel to Kirchmann, mid-January 1717, last part (L68, with 0069L-R)','L68',' The first words continue 0064L (paper G4), where Manteuffel answers the fourth of Görtz\'s arguments: the King of Poland is not so exhausted that he cannot make a diversion; only the grudge against the Danes and the hope of bringing the')+"""**0068R**

⟦negotiation with Baron Görtz⟧ to success ⟦hold us back⟧.¹ But for that, the ⟦concert would perhaps already be made⟧; and indeed, if
⟦we see that they go on counting us⟧ so entirely for nothing, ⟦our interest and necessity itself will oblige us⟧ to pass over the said considerations
and to make ⟦an effort to bring the King of Sweden to reason at last⟧, above all since ⟦we are no longer hindered in it by the
Confederates⟧.

From these four reflections, which I make in haste and on the point of stepping into the carriage, two others follow, which are:

1.) That ⟦Baron Görtz is wrong if he believes⟧, as almost appears from the ⟦reasoning he put to you, that the Estates of Sweden² would
be doing us⟧ a kind of charity in wishing ⟦to come to terms with us⟧.

2.) That the ⟦affairs of the King of Sweden⟧ are not by a long way ⟦in so good a state as they would like to persuade us⟧, and that at the very least it
depends only on ⟦the good⟧

**0069L**

⟦harmony between the allies to finish reducing him; which harmony cannot fail to [be restored] between them⟧ (although it is ⟦a little
disturbed at present⟧) when they see that it alone can lead them to the goal they have set themselves.

As for the two principal points on which ⟦Görtz⟧ wished to be enlightened, I cannot tell you from here whether ⟦the King⟧ will still be
disposed to abide by what was said before, since circumstances are no longer quite the same and ⟦Stanislas has again embittered the
King of Poland by the correspondence he has kept up⟧, as we know for certain, ⟦with the Confederates⟧. But I will inform you of it
⟦as soon as I am [at] Warsaw⟧.

Meanwhile I must tell you that ⟦Mr d'Ilgen [came] to see [me] yesterday with an air of [great] agitation, to⟧ tell me that he had news that
⟦Görtz had left⟧

**0069R**

⟦The Hague on the pretext of going to France, but that he was assured at the same time that he had gone only to Amsterdam, and that he was
staying there [disguised] [and] hidden⟧.³ Although I believe this news to be false, I thought I ought to inform you of it, so that you may be
the better on your guard.

¹ In the French the cipher begins "Negotiation avec le B. Goertz de Suede qui nous retiennent"; "bringing to success" stands in the clear on 0064L.
² "Les Etats de Suede" in cipher; the plain text of the time (0066R) has "le Roy de Suede".
³ The cipher has the letters of "deguise" but the first sign as a name code (no stroke seen); the plain text of the time (0067R) has "depuis, & caché" (since then, and hidden).
"""
D['L110']=head('Two letters of an unnamed informant at Berlin to Manteuffel, sent on in copy to Flemming on 8 January 1717 (L110)','L110')+"""**0109R** Copy of a letter [two or three words blotted out]

I was again today at Mr de Luderiz's and felt his pulse. As far as I could find out, he has made no proposals, but the court would be very
glad if he made some. I see, however, that Sweden notices how little inclined the court shows itself to exert itself further for
its allies, and that for this reason Sweden will not hasten to detach it by costly offers. On the contrary, it seems
to me that Sweden expects some advances on the side of the court [struck out: H. H.] ⟦[?]⟧ [above the line: of the Tsar], and the
advantages which it means to stipulate with the latter. I thought it my duty to report this to Your Excellency, being quite sure that you will
spare me and tear up my note.

If Your Excellency would have the kindness to let me have the papers which you were good enough to let me read this morning, that is,
that letter about the interview of H.¹ and the claims of the Tsar, and the answer of the court of Hanover to it, you would do me a particular
favour, for which I should show myself grateful if some such paper fell into my hands, as does not fail to happen at times. I swear to you
that nobody in the world will see them, and I will send them back within an hour. I am, etc.

P.S. I have seen today a letter which reasoned in a very curious manner about the answer given by the Tsar to the Emperor, and it said among
other things that the court of Hanover suspec-

**0110L**

ted that this letter had perhaps not come out of the Prussian chancery. If Your Excellency has this letter, you would do me a great favour
by letting me have it, with the repeated assurance that nobody will see it. I have the honour to send you the copy of the
rescript of which I spoke to you yesterday. The court of Hanover seems alarmed at the increase of troops which the King is said to have
resolved on. I have as yet heard nothing certain of it, and the thing seems to me the more doubtful as I do not see how it can be
carried out. I am, etc.

Copy of another.

The letter which Your Excellency did me the honour to write to me arrived in my absence. I give you a thousand thanks for your kindness
in letting me have the three papers I wished for. Your Excellency may count on my discretion most surely, and you will see further
in what follows that I am neither a babbler nor a coquette. I believe that the court of H. has great reason to believe that one of these papers came from
quite another pen than that of the man who signed it. The author has not been able to disguise his features, which show
themselves everywhere.

As to the correspondence which Your Excellency wishes to establish with me, I thank you most humbly for the honour you mean to do me. The
interests of our two masters are so common and so inseparable from one another that I have no difficulty in entering into such an exchange. But may Your
Excellency be pleased to allow me to ask two things of you for my safety. The 1.) is that Your Excellency ⟦let nothing of it⟧

**0110R**

⟦appear to Count Virmond, who is with you⟧; and as to the 2.), since I do not doubt that you are ⟦leaving one of your secretaries here, that I may
tell him the best-known things, to send them to Baron Manteuffel himself; and if there is some secret business on the carpet, that I
may make a short account of it in cipher, and that your secretary⟧ may be pleased to take the trouble to ⟦copy it in cipher in my presence and to
give me back my draft⟧. If Your Excellency agrees to these two points, I shall not fail to inform you from time to time of what comes to my
knowledge, and in that case you will have the goodness to devise such a cipher as you find suitable and fit to serve us. If Your
Excellency wishes to do me the honour of sending me word of something, I shall accept it with all possible respect, but I beg that it be either in the letter which ⟦[you]
may write to your secretary, or without any address⟧.

¹ Probably the interview of the Tsar and the King of Prussia at Havelberg, November 1716 (our note).
"""
D['C5']=head('Manteuffel to Flemming: letter of 5 January 1717 (0044R-0045L) and P.S. 2 of 8 January 1717 (0107R-0108L) (C5)','C5')+"""**0044R** Manteuffel. Berlin, 5 January 1717.

These lines are only to accompany the enclosed copies of a letter from ⟦Kirchmann⟧ and of the answer I thought I should make to it. I could
have gone into greater detail, but I thought I should first wait for the one that ⟦Kirchmann⟧ promises me of his conversations with
the tapestry-maker.¹

I do not know whether I have told Your Excellency the turn I gave, to ⟦Mr de Loss⟧, to the journey of ⟦Kirchmann⟧. I told him that, as there might
be some intrigue between ⟦Görtz and one of the allies⟧,

[at the foot, in another place of the page: at Warsaw, 12 January]

**0045L**

we had wanted to send ⟦Kirchmann⟧, as an old confidant of ⟦Baron Görtz, to Holland⟧, to try to dig out the truth of it. And he relished it
greatly and approved it. But what does Your Excellency say to ⟦Baron Görtz⟧'s sending for a mistress from Paris, and keeping her
magnificently? Were there, then, no more wenches² in Holland? It seems to me that in a certain sense he remains a young man for a very long
time. I am with respect Your Excellency's most humble and most obedient servant, Manteuffel.

To His Excellency my lord the Count of Flemming.

**0107R** Berlin, 8 January 1717. P.S. 2.

Your Excellency will remember what I had the honour to write to you on the subject of Messrs Hattenbach and Luderiz.

As many people believe that the latter, whatever he may say, is charged with some secret commission, I have set someone on him to try to
worm it out of him, and Your Excellency will see from the copy of two notes what this someone has reported to me. This someone, whose name I
will tell you by word of mouth, will write to me during my absence, and I hope that his correspondence, of which Your Excellency will find the terms in the
last of the said notes, will be very useful to us.

I shall tie up a like exchange with Mr ⟦Whitworth⟧,

[at the foot: at Warsaw, 19 January]

**0108L**

who is very ill content with ⟦his court⟧, and who will therefore write to me with all the more frankness. [initials]

To His Excellency my lord the Count of Flemming.

¹ "le tapissier": a cover name, it seems, for Görtz (our inference).
² "pulain" as written; the word is doubtful to us.
"""
D['L8_L67']=head('Manteuffel to Flemming, Berlin, 8 January 1717 (L8 and L67: one letter)','L8_L67',' Speakers in the audience are marked in the French by "Ego" (Manteuffel) and "Ille" (the King of Prussia, Frederick William I).')+"""**0083R** Berlin, 8 January 1717.

I was troubled that I was still lingering here, well imagining that Your Excellency awaits me with impatience. But I have just ⟦received a
piece of news which consoles me for this delay and which seems to me important enough⟧ to communicate it to you by express. ⟦An
honest man among our friends tells me that he has read in the original a report of Löllhöffel of 26 December, written from one end to the other in his own
hand⟧, and which has so far been seen only by ⟦3 persons, namely the King of Prussia, Mr d'Ilgen, and a third⟧

**0084L**

⟦who gave it to read⟧ *in summa confidentia* to the aforesaid honest man. ⟦Its contents are, according to what the latter dictated to me *ad
calamum*:⟧

1.) That ⟦the King of Poland⟧ has had it declared to ⟦the Confederates⟧ that he will have ⟦a Diet come together in 3 months from now, *cum omnibus
solennitatibus consuetis et cum libera voce vetandi*⟧.¹

2.) That meanwhile ⟦the Saxon troops and the Russians would stay in Poland⟧, and that ⟦the Poles⟧ are of the opinion among themselves that it would be better
⟦to⟧

**0084R**

⟦keep them 6 months more⟧ than to suffer the least ⟦breach of their ancient customs⟧.

3.) That the affairs of ⟦the dissidents are still going badly⟧; that this, however, is not ⟦the fault of the King, who would be very glad to see them
upheld and who had sent a trusted gentleman to the Confederates⟧ to give them to understand that His Majesty would not take it at all amiss if they tried
to ⟦maintain the said dissidents;² but that Your Excellency⟧

**0085L**

⟦was the greatest scourge of these people⟧; that it was you who supplied the ⟦weapons against them⟧, so much so that in ⟦a conference at the Jesuits'
you had pointed out the means of maintaining the article of the treaty that concerns them just as it was settled, and that you were stirring up the Bishop
of Cuiavia against them⟧.

4.) That this ⟦bishop had said³ to Prince Dolgorukov that Löllhöffel was⟧

**0085R**

right to ⟦plead for the dissidents⟧, because, ⟦the King of Prussia having taken from him⟧, as from all his servants, ⟦the greater part of
his former pension⟧, this minister could not ⟦subsist without the alms⟧ (that is the word which ⟦Löllhöffel⟧ used) of those
gentlemen.

5.) That ⟦the bishop and Your Excellency⟧ (but above all ⟦Your Excellency⟧) bridled so much on these occasions because, ⟦on a point of honour, you wished
absolutely⟧

**0086L**

⟦to uphold the treaty of which you had been the plenipotentiaries⟧.

6.) That ⟦Your Excellency had accused him of often spoiling affairs, and particularly that of the dissidents, by too much heat⟧, and that he was the cause
why the ⟦foreign ministers of the Catholic princes were intriguing⟧

**0086R**

⟦on his example against the dissidents, as he was for them⟧. But that ⟦Your Excellency did him wrong; that all the Polish ministers, and namely the Bishop of
Cuiavia himself, bore him witness that he had never⟧ spoken to them so little of business as at present; that ⟦of all the foreign Catholic ministers at
Warsaw⟧

**0087L**

there was only the ⟦nuncio alone who stirred against the dissidents⟧; and that, far from that, ⟦the Emperor's resident and the envoy of
France⟧ had given to understand ⟦to Löllhöffel that they had no thought of thwarting him⟧ in all that he might do ⟦for the dissidents, and that they were rather ready [to]
second him in it⟧.

**0088R**

Your Excellency will not take it amiss, if you please, that I beg you to show nothing to ⟦Löllhöffel⟧ of the above. I do not do so to imitate the Count
of Nostitz, but because it is certain that if ⟦Löllhöffel reported to the Court of Prussia that Your Excellency had been informed of
the contents of his said report, Mr d'Ilgen⟧ would not fail to guess ⟦by what channel it had been communicated to me, and to make a [certain] honest
man unhappy⟧.⁴

**0089L**

Your Excellency will remember, if you please, from my earlier letters, that the King of Prussia was cold to me, and that I had found means to
get back into favour. I have since been warned that this coldness had begun again. But as the warnings seemed to me a little suspect, because I had been told
that I should do well not to expose myself to speaking to him, I thought I ought to clear it up directly. And that is what I have just
done, in the following manner.

After having sought in vain to meet His Majesty somewhere, as if by chance, I had asked ⟦Mr de Printzen to request an audience of him on my behalf⟧. But
as the latter dawdled too long, I went today, although against etiquette, ⟦straight to⟧

**0089R**

⟦the antechamber of the favourites⟧. I was warned, ⟦even before going in, that the King was in a very bad humour⟧. And the truth is that he
has been, that he has been ⟦hardly accessible⟧ for a fortnight. However, being prepared for anything, that is, both for ⟦his good and for his bad humour, I
did not fail to go in⟧. As soon as the King caught sight of me, he asked me from afar when our troops would leave Poland. I answered him that that depended
on the Confederates, and

**0090L**

we then entered upon a full discussion of the affairs of Poland, the detail of which has nothing to do with my subject. Then I turned the
conversation to my departure, and told him that I had come expressly to ask for his orders. And to put him in a good humour I added
that Mr de Seckendorff had written to me that His Majesty had had a mind, some time ago, to have 600 of our horsemen; that I did not know,
in truth, whether we could let him have them, but that if he would tell me his feelings about it I would sound the King my master on
it. This overture pleased His Majesty greatly, and he told me that when the King had no more need of all his cavalry and was willing to let him have the
aforesaid 600 men, but without

**0091R**

horses, he would pay for them what they might be worth, etc.

He then brought the talk round to what we call ⟦the great affair⟧, and told me that ⟦our people had plundered too much [in] Poland, and
that they had thereby pushed the Poles into confederating out of season⟧, etc.; after which we went over together what has passed between us
in this matter, he reproaching me that ⟦by our⟧

**0092L**

⟦too small offers⟧ we had given to understand that we did not want the thing in earnest, and I him that ⟦by his too vast claims⟧ he had given
us to understand the same thing on his side. "Oh!" he answered me, "if ever ⟦I enter into such a project, it must be for very great
advantages⟧; for," he said, "there might be found in the course of time ⟦a King⟧⁵ ⟦who was not so much one of my friends as⟧

**0092R**

⟦the present one⟧, and who then, being ⟦sovereign, as he would be⟧ by the said project, ⟦would drive me myself or my successor of that time out of Berlin and out
of all my states⟧." (I: unhappily ⟦the King of Poland⟧, as I believe, has made the same reflection; for ⟦if the King of Prussia obtained all that Denmark⁶ has asked
of us⟧,) "not only ⟦would you be⟧

**0094L**

⟦much more powerful than all the rest of Poland⟧, but you ⟦would cut us off entirely from the Baltic Sea; and your successors, less our friends
perhaps than the King of Prussia, would make us perish⟧,⁷ without striking a blow, ⟦in our own states⟧, whenever the
fancy took them."

**0094R**

He: "I understand you; you believe that I ⟦could cut off your trade⟧; but that could not be done, since ⟦you would then carry it on by the
channel of the Russian ports⟧. Believe me," he said, "⟦one neighbour always holds the other in check⟧."

I: "That is true, but often ⟦2 neighbours get on together like thieves at a fair⟧,

**0095L**

and then the third is the dupe of it."

Thereupon ⟦the King of Prussia⟧ began to laugh with all his heart, and told me that indeed in such projects one must consider ⟦future times more than
the present⟧.

He wished to end with a very obliging compliment, which he charged me with for the King and for Your Excellency; and as he told me, among other
things, that he would remain a friend of the King our master as long as he had a drop of blood in his veins, and that he was persuaded of the same in
return, etc., I answered him that he filled me with joy by this assurance, because there were people who had made me suspect that he had changed his
feelings in this respect, etc.

**0095R**

At which he railed up and down at anyone who would meddle in altering his friendship for the King, and repeated the assurances which he
has given me so many times.

At last, to shorten my account, I put on the carpet all the matters which I believed might have been used to embitter him against us, and I thought that he would take
fire at one or another of them and so give me the opportunity to tell him our reasons; but he did not even seem to pay attention to
it. And I conclude from this that all that has happened is rather the doing of ⟦Mr d'Ilgen⟧ than that of His Majesty. What confirms me in this opinion is
that, having spoken a moment afterwards to

**0096L**

⟦Count Dönhoff⟧, and the latter having made me a long speech to commend to me the affairs of the dissidents, of the recognition,⁸ etc., assuring me
that we should give the King great pleasure by ending them to his liking, I told him that of all these matters the King of Prussia had not touched on the least
word to me, although he had talked with me alone for more than a good half-hour. The Count answered me, blushing, that even if
the master did not think of certain things, it was at least the duty of his ministry to think of them. To which I replied that I agreed with
that, but that the ministry ought to think of them in such a way that no falling-out came of it between the master

**0096R**

and his friends, and that I earnestly begged him to commend this precaution to ⟦his colleagues⟧, and above all to ⟦Löllhöffel⟧.

I enclose here a letter from the Count of Nostitz, and the extract of one from ⟦Vienna. Your Excellency will easily guess the authoress⟧ when I tell you
that it is a person into whose head I have expressly put it that ⟦she must meddle in affairs⟧. It is a ⟦correspondence which might one day⟧
be useful enough to us. *Sed de hoc et*

**0097L**

*aliis plura coram.*⁹

I wanted to send this letter off by express, as I said at the beginning, but I did not think of its being post day, nor that the ordinary post goes as fast as an
express.

Your Excellency's most humble and most obedient servant, E. Manteuffel.

To His Excellency my lord the Count of Flemming.

¹ "with all the customary solemnities and with the free voice of forbidding" (the *liberum veto*); the decipherment of the time has "votandi" (of voting).
² The cipher has "maintenir lesdits dissidents"; the decipherment of the time (0100L), "soutenir les droits des dissidents" (uphold the rights of the dissidents).
³ The cipher has "auoit a"; the decipherment of the time supplies the verb: "avoit dit au prince dolgor:".
⁴ The cipher has "elle mauroit ete communique en y de rendre": the words "en y" make no sense to us; the same letters stand over the line in the gloss of the time.
⁵ The cipher has "un le Roy"; the decipherment of the time (0102R), "un Roy de Pologne".
⁶ The cipher has the code 262, Denmark; the decipherment of the time (0103L) has "Ilgen" (code 202), which the sense wants. The words from "I: unhappily" to "asked of us" are Manteuffel's aside to Flemming.
⁷ The decipherment of the time (0103L) puts these lines in the third person, as Manteuffel's reflection ("il seroit plus puissant ... ses successeurs, moins de nos amis peutêtre que S.M. Pruss: d'apresent, nous auroient fait crever"). In the cipher Manteuffel addresses the King.
⁸ The recognition of the Prussian royal title (our note).
⁹ "But of this and other things more by word of mouth."
"""
for k,v in D.items(): (O/f'{k}_en.md').write_text(v,encoding='utf-8')
print(len(D))
