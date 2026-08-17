import json
def run(root):
 seq=['C','Am','F','G','C','Dm','G'];tension=[]
 for i,ch in enumerate(seq):tension.append({'position':i+1,'chord':ch,'tension':round((i%3)/2,2),'function':'tonic' if ch=='C' else 'dominant' if ch=='G' else 'predominant'})
 p=root/'artifacts/harmony_report.json';p.parent.mkdir(exist_ok=True);p.write_text(json.dumps({'progression':seq,'analysis':tension},indent=2));return p
