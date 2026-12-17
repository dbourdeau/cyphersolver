# Images 63–64: reading of the bare cipher runs (Clas Rålamb, Silistria, 1/11 May 1657)

Riksarkivet, Diplomatica Turcica, `SE/RA/2119/2119.1/I/2/2`, images `40008933_00063` (https://sok.riksarkivet.se/bildvisning/40008933_00063) and `40008933_00064` left page (https://sok.riksarkivet.se/bildvisning/40008933_00064).

A despatch from Clas Rålamb to King Charles X Gustav, dated *"Drestor uthi Silistria den 1/11 Maij Ao. 1657"* (signed *"Claß Rålamb"* on image 64 right). Written in clear Swedish with 10 interspersed bare cipher runs (204 code groups, 33 cipher words; no interlinear or marginal decipherment anywhere on the pages). This letter was outside the contact-sheet window inspected in the November 2026 round (which noted images 49–72 as uninspected).

Status: **read** (31 of 33 cipher words verbatim from the signs using `key_063.tsv` = 93.9%; 1 open/scribal code `28` in `ouänska[28]`, 1 re-inked scribal slip `86` for `80` in `{s/d}lätte`). Under the pre-existing November 2026 key alone (`verification_063/key_v1.tsv`), every word is already structurally legible except for the newly attested high-frequency `e`-homophone `107` (7×), `106 = a` (1×), the previously open codes `93 = p` (1×) and `15 = x` (1×), and the nulls `109` (4×), `30` (2×), `3` (1×).

## Marked reading

Marks: `{x/y}` the reading has `x` where `key_063.tsv` gives `y`; `[nn]` open code; `[?word]` context proposal for a word with an open code. Every unmarked word is verbatim from `decryption_063.txt` (rebuilt mechanically from `transcription_063.txt` and `key_063.tsv` via `scripts/decrypt.py`).

<!-- marked -->
L01	<han war> i
L02	förstone stålts <men sa mijcket> no
L03	gare war iag uti det <E. K. Mt:s>
L04	respect tilhörde <achtade> in
L05	tet hans store <och mehra> hoot
L06	än höfligheet lyke ord <At han>
L07	<och efter iag medh> modesti
L08	alitet <aftraddhe, begynte iag och> tala
L09	något högt <, wijsande honom hwadh deras>
L10	<stat skulle skillia om dee Eders Kongl. May:t> wän
L11	skap eller ouän ska[28] [?owänskap] hade
L12	<dett Jag> muskouiternes exagg
L13	erade
L14	<och huru hanss> gesanter nu uore <uthi Venedigh>
L15	<wijdh> portam wara uti {s/d}lä
L16	tte wilkor <och sardeles wara der mycket>
<!-- /marked -->

Notes on spelling and signs:
- `u`/`w` (`uore` = *wore*, `ouänskap` = *owänskap*, `muskouiternes` = *Muscouiternes*) and `i`/`j` (`iag` = *jag*) follow 17th-century Swedish orthography and this cipher's single-letter assignments (`33` = u/w, `17` = i/j).
- `L11`: `6 13 71 28` (`ska[28]`) stands directly opposite `6 13 71 93` (`skap`) in *"wänskap eller owänskap"*; both independent blind readers read `28` (rounded `2` + `8`), so `28` is either an unattested `p`-homophone or a scribal slip for `18` (`p`).
- `L12–L13`: `L13` (`8 10 71 12? 107` = `erade`) is written as the bottom-right catchword on image 63, completing `82 15 71 72 35` (`exagg`) at the end of `L12` (`exaggerade`, i.e., *exaggererade*). The clerk did not repeat the catchword at the top of image 64 left, which opens directly with *"och huru hanss ..."*.
- `L15–L16`: `86 9 39 37 74 107` reads `dlätte` with `86 = d` (attested on image 75, *medel*). Both blind readers read `86` on 4× crops; the second digit is heavily re-inked over a lighter loop, suggesting a scribal slip for `80` (`s`, *slätte wilkor*, "poor condition").

## The runs in their clear-text frame (approximate working transcription)

Cipher words are in **bold**.

> I går klockan 4 effter middagen ankom iag hijt till Dröster elliest Silistria, som ähr den förste Staden uthi Turkiske Gebitet, och residerer der Meleck Achamat Passa, hwilken är Supremus Silistriae Wizirius, Käijsarens Swåger, och har hooß honom stoor Credit. Jagh har blifwit aff honom temlig wäl Anfangen, och i dag warit till audience, han war **i förstone stålts**, men så mijcket **nogare war iag uti det** E. K. Mt:s **respect tilhörde**, achtade **intet hans store** och mehra **hoot än höfligheet lyke ord**. Altså [iag] repraesenterade honom dett som Kongl. Maij:tz befallning war, och efter iag medh **modestialitet** afträdde, begijnte iag och **tala något högt**, wijsande honom hwadh deras stat skulle skillia om dee Eders Kongl. Maij:t **wänskap eller owänska[28] hade**, och war intet som honom så mycket moverade, som dett Jag **Muscouiternes exaggerade** *(image 64 left)* och huru hanss **gesanter nu wore** uthi Venedigh, [fägnade mig] medh deras drick Cafe och Serbet, lät och intet aff för än iag honom måste tillsäija, dätt Jag i morgon för min afreese wille äta frukost hooß honom, hwilket är hooß dem ett extraordinarium. […]
>
> *(lower part of image 64 left)* … elliest hörs sakerna wijdh **Portam wara uti {s/d}lätte wilkor** och särdeles wara der mycket dyrdt, så att man nu måste kiöpa dätt brödh för een Rijkzorth, som tillförne har kostat 3 Asprer…
>
> *(dated and signed on image 64 right)* Drestor uthi Silistria den 1/11 Maij Ao. 1657 / Allra underdånigste ödmjuk och trogne tiänare Claß Rålamb.
