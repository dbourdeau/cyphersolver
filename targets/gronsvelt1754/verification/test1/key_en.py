N={"''857":'no value found; stands between "een de" and "cente"',"100":'o in "mogte"; draft has u in "kunnen", so the cipher probably spells "konnen"',"=839":'mark read as a bar; 837-840 with a caret are also "te", so perhaps a wrong mark',
"434":'draft: "dit alles" (line 1), "alles" (line 18); "dit" probably left out',"''253":'draft: "hy Heer" twice, "hy" once',":149":'draft: "Greve van Gronsvelt"',"687":'by position; out of alphabetical order, doubtful',"702":'by position; out of alphabetical order, doubtful',"624":'by position; doubtful order against 687',
"'404":'split of "om het Comptoir" uncertain',"'395":'split of "Comptoir" uncertain; figure 5 or 8',"v239":'draft: "soude zyn"',"113":'split of "ontfangen" uncertain',"=123":'split of "ontfangen" uncertain',"'''220":'split of "een decente" uncertain',"v85":'v35 or v85 on the image',"=328":'328 or 348 on the image',"=861":'read =861 twice'}
L=open('key.tsv').read().splitlines()[1:]
with open('key_en.tsv','w') as f:
    f.write("# Values taken by setting inv. 4430 scan 86 right, lines 1-20, against the draft on scan 86 left. ' '' ''' strokes, ^ caret, v caron, = bar, : two dots, ~ dash after the number\ngroup\tvalue\tplaces\tnote\n")
    for l in L:
        a,v,p=l.split('\t'); v=v.replace('(sans valeur)','?')
        if a=='100': v='o'
        if a=='434': v='alles'
        f.write(f'{a}\t{v}\t{p}\t{N.get(a,"")}\n')
print(len(L), [x for x in N if x not in {l.split(chr(9))[0] for l in L}])
