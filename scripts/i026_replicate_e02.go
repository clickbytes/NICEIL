// Independent standard-library Go reimplementation for I026b.
package main

import (
 "bufio"
 "crypto/sha256"
 "encoding/hex"
 "encoding/json"
 "fmt"
 "math"
 "os"
 "sort"
)

type Field struct { Value *float64 `json:"value"`; Status string `json:"status"` }
type Row struct { Z int `json:"Z"`; N int `json:"N"`; ME Field `json:"mass_excess_keV"`; Unc Field `json:"mass_excess_unc_keV"`; Source string `json:"mass_excess_source_status"` }
type Rec struct { split string; target, pred, mean float64 }

func assign(z int) string {
 h:=sha256.Sum256([]byte(fmt.Sprintf("NICEIL-E02-v1|%d",z)))
 b,_:=hex.DecodeString(hex.EncodeToString(h[:]))
 // Big-endian digest modulo 10, streamed to avoid big integers.
 r:=0; for _,v:=range b { r=(r*256+int(v))%10 }
 if r<6{return "train"}; if r<8{return "validation"}; return "test"
}
func binding(z,n int) float64 {
 a:=float64(z+n); zz,nn:=float64(z),float64(n); pair:=0.0
 if z%2==0&&n%2==0 {pair=12/math.Sqrt(a)} else if z%2==1&&n%2==1 {pair=-12/math.Sqrt(a)}
 return 15.75*a-17.8*math.Pow(a,2.0/3)-0.711*zz*(zz-1)/math.Pow(a,1.0/3)-23.7*(nn-zz)*(nn-zz)/a+pair
}
func metrics(rs []Rec, pred func(Rec)float64) map[string]any {
 e:=make([]float64,0,len(rs)); sum,ss,sa:=0.0,0.0,0.0
 for _,r:=range rs {x:=pred(r)-r.target;e=append(e,x);sum+=x;ss+=x*x;sa+=math.Abs(x)}
 sort.Slice(e,func(i,j int)bool{return math.Abs(e[i])<math.Abs(e[j])})
 n:=len(e); med:=(math.Abs(e[(n-1)/2])+math.Abs(e[n/2]))/2
 ix:=int(math.Ceil(.9*float64(n)))-1
 return map[string]any{"n":n,"MAE_MeV":sa/float64(n),"RMSE_MeV":math.Sqrt(ss/float64(n)),"mean_signed_error_MeV":sum/float64(n),"median_absolute_error_MeV":med,"p90_absolute_error_MeV":math.Abs(e[ix])}
}
func main(){
 path:="external/reference_data/normalized/ame2026.jsonl"; if len(os.Args)>1 {path=os.Args[1]}
 f,err:=os.Open(path); if err!=nil{panic(err)}; defer f.Close()
 sc:=bufio.NewScanner(f); sc.Buffer(make([]byte,4096),2*1024*1024); rows:=[]Rec{}
 for sc.Scan(){var r Row;if err=json.Unmarshal(sc.Bytes(),&r);err!=nil{panic(err)};if r.Z<2||r.N<2||r.ME.Status!="numeric"||r.Source!="unmarked_evaluated"||r.ME.Value==nil{continue}
 z,n:=r.Z,r.N; rows=append(rows,Rec{split:assign(z),target:*r.ME.Value/1000,pred:float64(z)*7.28897108+float64(n)*8.07131807-binding(z,n)}) }
 if err=sc.Err();err!=nil{panic(err)}
 tr:=[]Rec{};for _,r:=range rows{if r.split=="train"{tr=append(tr,r)}};mean:=0.0;for _,r:=range tr{mean+=r.target};mean/=float64(len(tr));for i:=range rows{rows[i].mean=mean}
 out:=map[string]any{"n_total":len(rows),"split_counts":map[string]int{},"primary":map[string]any{},"constant_baseline":map[string]any{}}
 counts:=out["split_counts"].(map[string]int);primary:=out["primary"].(map[string]any);base:=out["constant_baseline"].(map[string]any)
 for _,s:=range []string{"train","validation","test"}{part:=[]Rec{};for _,r:=range rows{if r.split==s{part=append(part,r)}};counts[s]=len(part);primary[s]=metrics(part,func(r Rec)float64{return r.pred});base[s]=metrics(part,func(r Rec)float64{return r.mean})}
 enc:=json.NewEncoder(os.Stdout);enc.SetIndent("","  ");if err=enc.Encode(out);err!=nil{panic(err)}
}
