import json,sys
def parse(path):
    cats=[];cur=None
    for line in open(path):
        c=[x.strip() for x in line.rstrip('\n').split('\t')]
        c+=['']*(11-len(c))
        if c[2]=='Cbet size':
            cur={'name':c[0],'note':c[1],'flops':[]};cats.append(cur);continue
        if not c[0]: continue
        def num(x):
            try: return float(x.replace('%',''))
            except: return None
        n=c[0]
        if n=='K42': n='K42r'
        n=n[:3].upper()+n[3:]
        if n=='852s' and any(f['n']=='852s' for g in cats for f in g['flops']): n='752s'
        cs=100.0 if c[2]=='POT' else num(c[2])
        f={'n':n,'note':c[1],'cs':cs if cs is not None else c[2],'cf':num(c[3]),'rs':c[4],'rf':num(c[5]),'rr':c[6]}
        if c[7] not in ('-',''):
            f.update({'ss':c[7],'sf':num(c[8]),'xs':c[9],'xf':num(c[10])})
        cur['flops'].append(f)
    return cats
print(json.dumps({'A':parse(sys.argv[1]),'K':parse(sys.argv[2]),'Q':parse(sys.argv[3])},separators=(',',':')))
