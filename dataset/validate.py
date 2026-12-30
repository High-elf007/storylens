"""Validate private JSONL labels and ensure authors/stories cannot leak across splits."""
import argparse,collections,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from evaluator import PARAMETERS

def validate(rows):
    errors=[];authors={};stories={};counts=collections.Counter();review_keys=set()
    for n,r in enumerate(rows,1):
        if not isinstance(r,dict):errors.append(f'Row {n}: expected object');continue
        for k in ('excerpt_id','story_id','author_id','reviewer_id','split','excerpt','rights_record'):
            if not isinstance(r.get(k),str) or not r[k].strip():errors.append(f'Row {n}: missing {k}')
        split=r.get('split');
        if split not in ('train','dev','test'):errors.append(f'Row {n}: split must be train/dev/test')
        else:
            for field,lookup in [('author_id',authors),('story_id',stories)]:
                value=r.get(field)
                if isinstance(value,str) and value.strip():
                    if value in lookup and lookup[value]!=split:errors.append(f'Row {n}: {field} occurs in more than one split')
                    lookup[value]=split
            counts[split]+=1
        k=(r.get('excerpt_id'),r.get('reviewer_id'))
        if all(isinstance(v,str) and v.strip() for v in k):
            if k in review_keys: errors.append(f'Row {n}: repeated reviewer/excerpt pair')
            review_keys.add(k)
        ratings=r.get('ratings')
        if not isinstance(ratings,dict) or set(ratings)!=set(PARAMETERS):errors.append(f'Row {n}: ratings must contain exactly ten parameter IDs')
        else:
            for param,value in ratings.items():
                if value is not None and (type(value) is not int or not 1<=value<=10):errors.append(f'Row {n}: {param} must be null or an integer from 1 to 10')
    if not rows:errors.append('No annotation records provided.')
    return errors,counts

def main():
    p=argparse.ArgumentParser();p.add_argument('jsonl');args=p.parse_args()
    try:
        with open(args.jsonl,encoding='utf-8') as f:rows=[json.loads(line) for line in f if line.strip()]
        errors,counts=validate(rows)
    except (OSError,json.JSONDecodeError) as e:print(f'Could not read JSONL: {e}',file=sys.stderr);return 2
    if errors:
        for e in errors:print(e)
        return 1
    print(f'Valid records: {len(rows)}; split counts: {dict(counts)}. Validation does not establish consent, label quality, statistical adequacy or model accuracy.')
    return 0
if __name__=='__main__':sys.exit(main())
