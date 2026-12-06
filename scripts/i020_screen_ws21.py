#!/usr/bin/env python3
"""Screen whether AME2016 published fields reproduce the WS21 training counts."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'external/reference_data'
RAW=BASE/'raw/ame2016/mass16.txt'
def classify(s):
 s=s.strip()
 if not s:return 'blank'
 if '*' in s:return 'not_calculable'
 if '#' in s:return 'estimated'
 try:float(s);return 'numeric'
 except ValueError:return 'invalid'
def main():
 b=RAW.read_bytes(); manifest=json.loads(RAW.with_suffix('.txt.manifest.json').read_text())
 assert hashlib.sha256(b).hexdigest()==manifest['sha256']
 rows=[]
 for no,line in enumerate(b.decode('ascii').splitlines(),1):
  if no<=39:continue
  try:z=int(line[9:14]);n=int(line[4:9]);a=int(line[14:19])
  except ValueError:continue
  me=line[28:41];unc=line[41:52]
  rows.append((z,n,a,classify(me),classify(unc),float(unc.replace('#','')) if classify(unc) in ('numeric','estimated') else None,line))
 train=[r for r in rows if r[0]>=8 and r[1]>=8 and r[3]=='numeric' and r[4]=='numeric' and r[5]<150]
 test=[r for r in rows if r[0]>=8 and r[1]>=8 and r[3]=='numeric' and r[4]=='numeric' and 150<r[5]<400]
 def serialize(rs):return ''.join(f'{r[0]},{r[1]},{r[2]}\n' for r in sorted(rs,key=lambda r:(r[0],r[1],r[2]))).encode()
 for name,rs in [('train_candidate',train),('test_candidate',test)]:
  out=BASE/'reconstructed_fit_sets'/f'ws21_ame2016_{name}.csv';out.parent.mkdir(parents=True,exist_ok=True)
  out.write_bytes(b'Z,N,A\n'+serialize(rs))
 print(json.dumps({'raw_sha256':manifest['sha256'],'bytes':len(b),'parsed_records':len(rows),'training_candidate_count':len(train),'published_training_count':2314,'training_count_match':len(train)==2314,'training_keys_sha256':hashlib.sha256(serialize(train)).hexdigest(),'test_candidate_count':len(test),'published_test_count':60,'test_count_match':len(test)==60,'test_keys_sha256':hashlib.sha256(serialize(test)).hexdigest(),'selection':'Z,N>=8; mass and uncertainty fields numeric/unmarked; uncertainty <150 keV (training), 150<uncertainty<400 keV (reported test subset)','postfit_coverage_computed':False},indent=2,sort_keys=True))
if __name__=='__main__':main()
