#!/usr/bin/env python3
"""Reconstruct historical mass-model fit candidates from published AME selection rules."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'external/reference_data'
MODELS={
 'FRDM2012': {'edition':'AME2003','raw':'raw/ame2003/mass.mas03','manifest':'raw/ame2003/mass.mas03.manifest.json','fit_count':2149,'table':'model_audits/i003/frdm2012.json'},
 'HFB-24': {'edition':'AME2012','raw':'raw/ame2012/mass.mas12','manifest':'raw/ame2012/mass.mas12.manifest.json','fit_count':2353,'table':'model_audits/i003/hfb24-dat'},
}
def token_status(x):
 x=x.strip()
 if not x:return 'blank'
 if '*' in x:return 'not_calculable'
 if '#' in x:return 'estimated'
 try:float(x);return 'numeric'
 except ValueError:return 'invalid'
def parse_ame(path):
 rows=[]
 for line_no,line in enumerate(path.read_text(errors='replace').splitlines(),1):
  if line_no<=39 or len(line)<41:continue
  try:
   # AME2003/2012 header format: cc,i3,i5,i5,i5,1x,a3,a4,1x,f13.5,...
   n=int(line[4:9]);z=int(line[9:14]);a=int(line[14:19]);me=line[28:41]
  except ValueError:continue
  rows.append({'line':line_no,'Z':z,'N':n,'A':a,'me':me,'status':token_status(me),'raw':line})
 return rows
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 out={}; keysets={}
 for model,cfg in MODELS.items():
  raw=BASE/cfg['raw']; manifest=json.loads((BASE/cfg['manifest']).read_text()); assert sha(raw.read_bytes())==manifest['sha256']
  rows=parse_ame(raw); selected=[r for r in rows if r['Z']>=8 and r['N']>=8 and r['status']=='numeric']
  keys=sorted((r['Z'],r['N'],r['A']) for r in selected); serialized=''.join(f'{z},{n},{a}\n' for z,n,a in keys).encode()
  keysets[model]=set(keys)
  local=BASE/'reconstructed_fit_sets'/f'{model.lower().replace("-","")}_ame_keys.csv';local.parent.mkdir(parents=True,exist_ok=True);local.write_bytes(b'Z,N,A\n'+serialized)
  if model=='FRDM2012':
   table=json.loads((BASE/cfg['table']).read_text()); model_keys={(int(r[0]),int(r[1]),int(r[0])+int(r[1])) for r in table['rows']}
  else:
   model_keys=set()
   for line in (BASE/cfg['table']).read_text(errors='replace').splitlines()[3:]:
    p=line.split()
    if len(p)>=2:
     try:z,a=int(p[0]),int(p[1]);model_keys.add((z,a-z,a))
     except ValueError:pass
  out[model]={'edition':cfg['edition'],'raw_sha256':manifest['sha256'],'rows_parsed':len(rows),'selection':'Z>=8,N>=8, raw mass excess numeric and unmarked','selected_count':len(keys),'published_fit_count':cfg['fit_count'],'count_matches':len(keys)==cfg['fit_count'],'keys_sha256':sha(serialized),'local_keys_sha256':sha(local.read_bytes()),'model_table_sha256':sha((BASE/cfg['table']).read_bytes()),'fit_keys_in_model_table':len(set(keys)&model_keys),'fit_keys_absent_model_table':len(set(keys)-model_keys),'fit_keys_with_model_value':len(set(keys)&model_keys)}
  assert len(keys)==cfg['fit_count']
 # Aggregate post-fit AME2026 parent/stencil coverage, not energies or scores.
 current=[json.loads(s) for s in (BASE/'normalized/ame2026.jsonl').read_text().splitlines()]
 current_by={(r['Z'],r['N'],r['A']):r for r in current}
 for model,trained in keysets.items():
  train_zn={(z,n) for z,n,a in trained}; train_A={a for z,n,a in trained}
  eligible=[r for r in current if r['Z']>=8 and r['N']>=8 and r['mass_excess_source_status']=='unmarked_evaluated' and r['mass_excess_keV']['status']=='numeric']
  after=[r for r in eligible if (r['Z'],r['N']) not in train_zn and all(abs(r['A']-a)>2 for a in train_A)]
  stencil=[]
  for r in after:
   z,n,a=r['Z'],r['N'],r['A']
   keys=[(z,n,a),(z,n-1,a-1),(z,n-2,a-2)]
   if all(k in current_by and current_by[k]['mass_excess_source_status']=='unmarked_evaluated' and current_by[k]['mass_excess_keV']['status']=='numeric' for k in keys):stencil.append((z,n,a))
  out[model]['ame2026_unmarked_parent_count']=len(eligible)
  out[model]['ame2026_after_exact_fit_and_A_neighbor_embargo']=len(after)
  out[model]['ame2026_after_embargo_complete_S2n_stencil']=len(stencil)
  out[model]['ame2026_complete_S2n_stencil_hash']=sha(''.join(f'{z},{n},{a}\n' for z,n,a in sorted(stencil)).encode())
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()
