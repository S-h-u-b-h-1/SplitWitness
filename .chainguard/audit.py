"""SplitWitness. A standard-library check for generative AI eval fixtures."""
import sys, csv, re, unicodedata, json
from pathlib import Path

def key(s):
    return ' '.join(unicodedata.normalize('NFKC',s).casefold().split())

def audit(folder):
    root=Path(folder)
    issues=[]
    seen={}
    counts={}
    contract=json.loads((root/'contract.json').read_text(encoding='utf8'))
    if not isinstance(contract,dict) or not contract or any(not isinstance(k,str) or not k or type(n)!=int or n<1 for k,n in contract.items()):
        raise ValueError('Expected a positive minimum for each required cohort.')
    for name in ('train','eval'):
        with (root/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f)
            if reader.fieldnames!=['cohort','prompt','label']:raise ValueError(name+'.csv must have columns cohort,prompt,label')
            num=0
            for row in reader:
                num+=1
                loc=f'{name}.csv:{reader.line_num}'
                if None in row or not all(v and v.strip() for v in row.values()):
                    issues.append(loc+' malformed or missing value');continue
                p=key(row['prompt'])
                if p in seen:
                    old,split,label=seen[p]
                    kind='cross-split overlap' if split!=name else 'duplicate prompt'
                    if label!=key(row['label']):kind+=' with conflicting label'
                    issues.append(f'{loc} {kind} against {old}. Keep one canonical example in one split.')
                    continue
                seen[p]=(loc,name,key(row['label']))
                if name=='eval':counts[row['cohort']]=counts.get(row['cohort'],0)+1
            if not num:issues.append(name+'.csv has no cases')
    for c,n in contract.items():
        if counts.get(c,0)<n:issues.append(f'eval.csv cohort {c} has {counts.get(c,0)} cases, requires {n}')
    return issues

if __name__=='__main__':
    try:
        problems=audit(sys.argv[1] if len(sys.argv)>1 else 'dataset')
    except (OSError,ValueError,csv.Error) as e:
        print('Cannot audit fixture:',type(e).__name__);sys.exit(2)
    for msg in problems:print(msg)
    if not problems:print('SplitWitness passed.')
    sys.exit(int(bool(problems)))
