# Giuseppe Mazzini to Emilio Sceberras, Malta, 1854 (not in the catalogue): an address in Genoa, in numbers that count the letters of Foscolo's Dei Sepolcri

Status: read. 11 of 13 cipher words come whole from the attested key (85%). Two words have one wrong number each and are marked; with 13 cipher words the short-text floor (two holes) applies.

Contributed by warrofua (issue #3744; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

Mazzini writes to his agent in Malta how to send on the name of a leader in Naples. The address stands in numbers. The letter says that the numbers are to be copied to "Manz[oni]" for the explanation; it does not name the key.

## The key

The first seven lines of Ugo Foscolo's Dei Sepolcri, letters only, numbered from 1 to 200 without a break:

> All'ombra de' cipressi e dentro l'urne
> Confortate di pianto è forse il sonno
> Della morte men duro? Ove più il Sole
> Per me alla terra non fecondi questa
> Bella d'erbe famiglia e d'animali,
> E quando vaghe di lusinghe innanzi
> A me non danzeran l'ore future

The same poem is Mazzini's key by line and letter in targets/mazzini1870salvatori. warrofua found the place by trying a large collection of Italian verse with the letters counted straight through.

| document | words whole / all | share | state |
|---|---|---|---|
| sceberras1854: Giuseppe Mazzini, London, to Emilio Sceberras, Malta, [1854] (vol. LIII pp. 319-320) | 11/13 | 84.6% | read |

## Checks

- The 74 numbers compared with the page image of vol. LIII p. 319: no difference from issue #3744.
- Decoded again with the verse text: 11 of 13 words whole, 72 of 74 letters.
- control.py: spelled words of three letters or more with the real verse against 2,000 shuffles of its 200 letters: 10 of 10, and none in any shuffle.

## Transcription doubts

- sceberras1854.g09 `57.25.46` - read: s[a]n; checked: image, decode, transcription; key gives son; 25 (o) for 45 (a), one digit. Counted as a hole.
- sceberras1854.g11 `22.18.30` - read: ni[c]; checked: image, decode, transcription; key gives nie; 30 (e) for 31 (c), one digit. Counted as a hole.

## Remaining gaps

- sceberras1854.g09 `57.25.46` (s[a]n) - blocker: needs-physical-access: 25 (o) for 45 (a), one digit
- sceberras1854.g11 `22.18.30` (ni[c]) - blocker: needs-physical-access: 30 (e) for 31 (c), one digit

## Escalation

- [x] siblings: no other letter of vol. LIII in this key was reported.
- [x] clear-pages: the clear text fits.
- [x] known-keys: the poem is known from mazzini1870salvatori.
- [x] print: both printings have the same numbers.
- [x] key-rebuild: not needed, the key is a printed poem.
- [x] retry: both wrong numbers are one digit from the right one.
- [ ] physical: the autograph would show whether Mazzini or the copy slipped.

## Who

warrofua, with Anthropic Claude: letter found, key text and reading (issue #3744). William L. L. Williams V had shown the poem as a Mazzini key (mazzini1870salvatori). Reviewed for the maintainers by an AI agent.
