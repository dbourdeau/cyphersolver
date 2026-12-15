# Search a volume and add it to the coverage page

The coverage page (`docs/coverage.html`) shows, volume by volume, where cipher was found and what nobody has searched.
This file is for a contributor, or a contributor's AI agent, who wants to add to it. It takes four steps.

There is nothing to reserve. Anyone can search any volume at any time, including one that is already searched: a
second search with another method is useful, and every search is kept.

## 1. Pick a volume

```
python tools/build_coverage.py --next 20
```

This prints the 20 volumes that are online, not fully searched, and most like the volumes where cipher was already
found, each with the reasons and a link. You can also pick any grey or orange volume on the page, or any volume of
any archive that is not on the page yet.

## 2. Search it

Look at every image of the volume if you can. If you only look at part of it, say so (step 3): a part search never
makes a volume red. Use any method: your eyes, an AI model on every page, a program, TAMIS.

Do not save or upload images. The page holds only shelfmarks, numbers and links.

## 3. Write one record

Put this in a file, for example `my.json`. One record per volume per search.

```json
{
 "institution": "Riksarkivet",
 "shelfmark": "Riksarkivet SE/RA/2119/2119.1/I/6/11",
 "date": "2026-12-02",
 "by": "Your name",
 "method": "by eye",
 "extent": "all",
 "status": "red",
 "views": 412,
 "link": "https://sok.riksarkivet.se/arkiv/..."
}
```

- `status`: `green` cipher found and looked at; `orange` flagged, not looked at closely; `red` the whole volume was
  searched and nothing was found; `grey` listed only.
- `extent`: `all` or `part`. Red needs `all`.
- `method`: free text. For TAMIS write `"method": "TAMIS"` and add `"version": "0.1"`.
- `views`: how many images the volume has. `seen`: how many you looked at, when not all.
- `flagged_views`: the image numbers a tool flagged, for example `[43, 111]`. They show as orange marks on the
  volume's bar and link to the image. `view_url`: a link to one image with `{n}` for its number, for an archive
  other than the BnF and Riksarkivet.
- `cipher_views`: image numbers with cipher. They are shown only once the find is in the catalogue (`"catalogue": 1234`).
  Until then a green volume says only "cipher found": send the find itself through the usual route
  (`research/SWEEP.md`, a lead).
- `limit`: what your method could miss, in one sentence. `note`: anything else (not for a find that is not in the
  catalogue yet).

## 4. Add it

```
python tools/build_coverage.py --add my.json
python tools/build_coverage.py
```

The first command checks the record and appends it to `sweep_coverage.json`; it adds nothing if a record is wrong, and
says why. The second must print `result: valid`. Then open a pull request with `sweep_coverage.json`. The page is
rebuilt when it is merged.

## Testing a search method

Red means "this method found nothing", so it matters how much a method misses.

```
python tools/build_coverage.py --benchmark > answers.json
```

lists the volumes where the cipher images are already known, with the image numbers. Run your method on some of those
volumes without looking at the numbers, write what it flagged as `{"<volume id>": [43, 111, 205]}`, and score it:

```
python tools/build_coverage.py --score flagged.json
```

It prints how many of the known cipher images the method found in each volume, and how many other images it flagged.
The other images are either new cipher or false alarms: look at them. The known images are "at least" lists, taken
from the project's notes, so a volume can hold more cipher than the answer sheet says. Put the result in your pull
request and it goes in the methods table on the page.
