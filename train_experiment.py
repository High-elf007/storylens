"""Exploratory leave-one-work-out experiment, not a production scoring model."""
import argparse,json,re
from pathlib import Path
import fitz
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.model_selection import LeaveOneOut
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

PARAMETERS=['reason_to_read','conflict_and_stakes','distinct_characters','relationships','curiosity','emotional_involvement','distinct_setting','progression','choices_consequences','tension']
# Prior provisional assistant judgments, not independently reviewed and not reader outcomes.
WORKS=[
 {'id':'lotr','file':'Tolkien-J.-The-lord-of-the-rings-HarperCollins-ebooks-2010.pdf','pages':[50,95,165,250,390], 'scores':[9,9,9,9,9,9,9,9,9,9]},
 {'id':'harry_potter','file':'harrypotter.pdf','pages':[15,70,130,200,270], 'scores':[9,8,9,9,9,9,9,8,8,8]},
 {'id':'game_of_thrones','file':'e72f9f1f181a66887baa7270037c582e.pdf','pages':[7,115,215,410,705], 'scores':[9,9,9,9,9,9,9,9,9,9]},
 {'id':'narnia','file':'the_complete_chronicles_of_narnia__volumes_1-7_in_order_of_publication__1.pdf','pages':[4,20,40,60,76], 'scores':[9,8,8,8,8,8,9,8,8,8]},
 {'id':'sherlock','file':'sherlock_holmes__the_ultimate_c_-_arthur_conan_doyle.pdf','pages':[520,540,560,580,600,620], 'scores':[9,9,9,8,9,8,8,8,8,9]},
]

def extract_features(text):
    words=re.findall(r"\b[\w]+(?:['’][\w]+)?\b",text.lower())
    if len(words)<50:raise ValueError('Too little extracted text')
    sentences=[x for x in re.split(r'(?<=[.!?])\s+',text.strip()) if x.strip()]
    paragraphs=[x for x in re.split(r'\n\s*\n',text.strip()) if x.strip()]
    return np.array([len(words),len(sentences),len(words)/len(sentences),len(paragraphs),len(set(words))/len(words),text.count('?')/len(words)*100,text.count('!')/len(words)*100,(text.count('“')+text.count('"'))/len(words)*100],dtype=float)

def read_samples(root,spec):
    pdf=root/spec['file']
    if not pdf.is_file():raise FileNotFoundError(f'Missing {spec["file"]} in {root}')
    with fitz.open(pdf) as doc:return '\n\n'.join(doc[p-1].get_text() for p in spec['pages'])

def run(root):
    X=np.array([extract_features(read_samples(root,w)) for w in WORKS]);Y=np.array([w['scores'] for w in WORKS],dtype=float)
    pred=np.zeros_like(Y);base=np.zeros_like(Y)
    for train,test in LeaveOneOut().split(X):
        model=make_pipeline(StandardScaler(),Ridge(alpha=10.0));model.fit(X[train],Y[train]);pred[test]=np.clip(model.predict(X[test]),1,10);base[test]=Y[train].mean(axis=0)
    # Fit a final exploratory model on all five samples, but do not release it for scoring.
    final_model=make_pipeline(StandardScaler(),Ridge(alpha=10.0));final_model.fit(X,Y)
    dims=[{'parameter':p,'model_mae':round(float(np.mean(np.abs(Y[:,i]-pred[:,i]))),3),'mean_baseline_mae':round(float(np.mean(np.abs(Y[:,i]-base[:,i]))),3),'label_range':[int(Y[:,i].min()),int(Y[:,i].max())]} for i,p in enumerate(PARAMETERS)]
    return {'work_count':len(WORKS),'sampled_pdf_pages':sum(len(w['pages']) for w in WORKS),'samples_per_work':{w['id']:w['pages'] for w in WORKS},'model':'standard-scaled ridge regression; leave-one-work-out; final fit on all five (not exported)','labels':'Prior assistant-proposed provisional work scores; no independent review or reader data','overall_model_mae':round(float(np.mean(np.abs(Y-pred))),3),'overall_baseline_mae':round(float(np.mean(np.abs(Y-base))),3),'per_parameter':dims,'release_status':'NOT READY: five works, nearly constant subjective labels, no reader outcomes; do not use to score writers or predict retention.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--pdf-dir',type=Path,required=True);p.add_argument('--out',type=Path);args=p.parse_args()
    result=json.dumps(run(args.pdf_dir),indent=2);print(result)
    if args.out:args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(result+'\n')
if __name__=='__main__':main()
