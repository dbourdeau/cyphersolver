"""Control for the first name (run2, groups 1-9: 96 20 66 31 20 96 39 30 2).
Once run3 gives BUCER (22 50 21 30 75, named in clear in Maynard's later letters), group 30 = e is fixed. The first name then
has 9 letters, letters 1 = 6 and 2 = 5, letter 8 = e, 7 different letters, none of them b, u, c or r (each group is
one letter). The test asks which English male given names of the period fit that pattern.
NAMES: forms found in 17th-century English parish registers (a broad list, written out here; Latin and spelling
variants included). Run: python3 control.py"""
NAMES = """aaron abel abraham absalom adam adrian alan alban albert alexander alfred allan ambrose amos andrew anthony
archibald arnold arthur augustine austin baldwin barnabas bartholomew basil benedict benjamin bernard bevis caleb charles
christopher clement cornelius cuthbert cyprian daniel david denis dionysius dudley ebenezer edmund edward edwin eleazar
elias elijah elisha emanuel enoch ephraim erasmus ezekiel felix ferdinand francis gabriel gamaliel geoffrey george gerard
gervase gideon gilbert giles godfrey gregory griffith hamlet hannibal harry hector henry herbert hercules hezekiah hosea
hugh humphrey ichabod isaac isaiah israel jabez jacob james jasper jedediah jeremiah jeremy jerome jervis joachim job joel
john jonah jonas jonathan joseph joshua josiah lancelot laurence lawrence leonard lewis lionel lodowick luke malachi mark
marmaduke martin matthew matthias maurice meredith micah michael miles mordecai morgan moses nathan nathaniel nehemiah
nicholas noah obadiah oliver owen patrick paul percival peregrine peter philemon philip phineas ralph randal randolph
reginald reuben reynold richard robert roger rowland samson samuel saul sebastian silas simeon simon solomon stephen
theophilus thomas timothy tobias tristram valentine vincent walter william zachary zacharias zebedee""".split()

def fits(n):
    return (len(n) == 9 and n[0] == n[5] and n[1] == n[4] and n[7] == "e" and len(set(n)) == 7
            and not set(n) & set("bucr"))

hits = [n for n in NAMES if fits(n)]
print(f"{len(NAMES)} names; fit the pattern: {hits}")
# letters a, e, i, n in the right places are cheap; how many 9-letter names have the two repeats alone?
rep = [n for n in NAMES if len(n) == 9 and n[0] == n[5] and n[1] == n[4]]
print(f"9 letters with letters 1=6 and 2=5: {rep}")
