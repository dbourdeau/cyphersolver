import sys,site; sys.path.append(site.getusersitepackages())
import openpyxl
w=openpyxl.load_workbook(sys.argv[1],read_only=True)
for s in w:
    print('##',s.title,s.max_row)
    for i,r in enumerate(s.iter_rows(values_only=True)):
        if i<int(sys.argv[2]): print([str(c)[:70] for c in r if c is not None])
