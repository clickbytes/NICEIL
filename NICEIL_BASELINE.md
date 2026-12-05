# NICEIL — E00 / Baseline Demonstration

**Status: TESTED (demonstracja własna, bez niezależnej walidacji).**

Wykonano kod poniżej w Python 3.13.5, NumPy 2.3.5, float64, deterministycznie, bez dopasowania do danych i bez użycia bazy mas. Nie zachowano kodu z wcześniejszej rozmowy, więc nie można potwierdzić jego tożsamości z poniższym. Ten jawny eksperyment odtwarza jednak wartości 7040, 10 264 i maksymalne Z=173 oraz N=424 w konkretnym modelu i zakresie. Liczba kombinacji dla Z=2–250, N=2–1000 wynosi 248 751, nie 249 750. To nowy, reprodukowalny punkt odniesienia, nie walidacja całej wcześniejszej hipotezy.

## Definicja

Model SEMF, parametry a_v=15.75, a_s=17.8, a_c=0.711, a_a=23.7, a_pair=12 MeV; pairing ±12/√A. To wybrane do demonstracji współczynniki, nie optymalne parametry ustalone przez pomiar. Dla każdej siatki uwzględniono wyłącznie Z,N≥2, żeby wszystkie cztery testowane różnice separacji miały nieujemne liczniki; wyklucza to rzeczywiste lekkie nuklidy. Model szacuje też niektóre nierealistyczne układy córek z Z=0 lub N=0; nie należy traktować tego jako wiarygodnego modelu ich istnienia. Maski: B>0 i min(S1n,S1p,S2n,S2p)>10⁻⁹ MeV. Dodatkowy, **wyłącznie schematyczny** filtr klasycznej podatności na rozszczepienie x=E_C/(2E_surface)<1, nie pełen model barier, rozszczepień ani czasów życia. Nie uwzględniono korekt elektronowych, efektów powłokowych, kanałów α/β, rezonansów ani niepewności. Nie stosować do wniosków o liczbie istniejących jąder. Cel: sprawdzić, czy liczebność i obrys zależą od zakresu i filtrów.

## Wykonane wyniki

| Siatka (Z,N) / λ | Liczba punktów | B + separacje | Dodatkowy filtr x<1 | Maks. Z po filtrze | Maks. N po filtrze | Dotyka krawędzi Z/N po filtrze? |
|---|---:|---:|---:|---:|---:|---|
| Z2-120_N2-400 | 47481 | 7040 | 7040 | 120 | 282 | True/False |
| Z2-200_N2-400 | 79401 | 13992 | 10226 | 169 | 400 | False/True |
| Z2-250_N2-1000 | 248751 | 19922 | 10264 | 173 | 424 | False/False |
| Z2-350_N2-1500 | 523151 | 22198 | 10264 | 173 | 424 | False/False |
| lambda=0.0 | 62001 | 31995 | 31995 | 250 | 250 | True/True |
| lambda=0.25 | 62001 | 23440 | 23440 | 250 | 250 | True/True |
| lambda=0.5 | 62001 | 15655 | 15655 | 214 | 250 | False/True |
| lambda=0.75 | 62001 | 11051 | 10901 | 167 | 250 | False/True |
| lambda=1.0 | 62001 | 8037 | 7705 | 140 | 250 | False/True |

Test idealizowanej symetrii przy λ=0: maksymalna różnica |B(Z,N)−B(N,Z)| = **0 MeV** na symetrycznej siatce 2–250. To kontrola algebraiczna modelu, nie odkrycie nowej symetrii natury. Filtr klasycznej podatności ma arbitralnie ograniczony zakres stosowalności; zamknięcie w tym modelu, jeżeli wystąpiło, nie jest fizyczną granicą pierwiastków. Zmiany λ wykonano na kwadratowej siatce, więc nie porównuj ich liczebności bezpośrednio ze skanami o innych granicach. Przed wnioskami o geometrii należy wykonać pełne E03–E08 i benchmark AME.

## Kod do odtworzenia

```python
import numpy as np
import json

def binding(z,n,lam=1.0):
    z,n=np.asarray(z,dtype=float),np.asarray(n,dtype=float)
    a=z+n
    safe=np.where(a>0,a,1.)
    pair=np.where((z%2==0)&(n%2==0),12/np.sqrt(safe),np.where((z%2==1)&(n%2==1),-12/np.sqrt(safe),0.))
    b=15.75*safe-17.8*safe**(2/3)-lam*0.711*z*(z-1)/safe**(1/3)-23.7*(n-z)**2/safe+pair
    return np.where((a>0)&(z>=0)&(n>=0),b,np.nan)

def scan(zmax,nmax,lam):
    z,n=np.meshgrid(np.arange(2,zmax+1),np.arange(2,nmax+1),indexing='ij')
    b=binding(z,n,lam)
    sep=np.minimum.reduce([b-binding(z,n-1,lam),b-binding(z-1,n,lam),b-binding(z,n-2,lam),b-binding(z-2,n,lam)])
    mask=(b>0)&(sep>1e-9)
    # Schematic classical fissility condition only, not a lifetime or full fission barrier model.
    a=z+n
    x=lam*.711*z*(z-1)/(2*17.8*a)
    screened=mask&(x<1)
    def describe(m):
        return dict(count=int(m.sum()),max_z=int(z[m].max()) if m.any() else None,max_n=int(n[m].max()) if m.any() else None,touch_z_max=bool(m[-1,:].any()),touch_n_max=bool(m[:,-1].any()),count_Z2_120=int((m&(z<=120)).sum()))
    return dict(shape=list(mask.shape),combinations=int(mask.size),separation=describe(mask),fissility_screen=describe(screened))

if __name__=='__main__':
    out={}
    for zmax,nmax in [(120,400),(200,400),(250,1000),(350,1500)]:
        out[f'Z2-{zmax}_N2-{nmax}']=scan(zmax,nmax,1.)
    for lam in [0.,.25,.5,.75,1.]:
        out[f'lambda={lam}']=scan(250,250,lam)
    z,n=np.meshgrid(np.arange(2,251),np.arange(2,251),indexing='ij')
    out['lambda0_mirror_max_abs_MeV']=float(np.max(np.abs(binding(z,n,0)-binding(n,z,0))))
    print(json.dumps(out,indent=2,sort_keys=True))
```

## Pełny wynik JSON

```json
{
  "Z2-120_N2-400": {
    "combinations": 47481,
    "fissility_screen": {
      "count": 7040,
      "count_Z2_120": 7040,
      "max_n": 282,
      "max_z": 120,
      "touch_n_max": false,
      "touch_z_max": true
    },
    "separation": {
      "count": 7040,
      "count_Z2_120": 7040,
      "max_n": 282,
      "max_z": 120,
      "touch_n_max": false,
      "touch_z_max": true
    },
    "shape": [
      119,
      399
    ]
  },
  "Z2-200_N2-400": {
    "combinations": 79401,
    "fissility_screen": {
      "count": 10226,
      "count_Z2_120": 7040,
      "max_n": 400,
      "max_z": 169,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "separation": {
      "count": 13992,
      "count_Z2_120": 7040,
      "max_n": 400,
      "max_z": 200,
      "touch_n_max": true,
      "touch_z_max": true
    },
    "shape": [
      199,
      399
    ]
  },
  "Z2-250_N2-1000": {
    "combinations": 248751,
    "fissility_screen": {
      "count": 10264,
      "count_Z2_120": 7040,
      "max_n": 424,
      "max_z": 173,
      "touch_n_max": false,
      "touch_z_max": false
    },
    "separation": {
      "count": 19922,
      "count_Z2_120": 7040,
      "max_n": 642,
      "max_z": 250,
      "touch_n_max": false,
      "touch_z_max": true
    },
    "shape": [
      249,
      999
    ]
  },
  "Z2-350_N2-1500": {
    "combinations": 523151,
    "fissility_screen": {
      "count": 10264,
      "count_Z2_120": 7040,
      "max_n": 424,
      "max_z": 173,
      "touch_n_max": false,
      "touch_z_max": false
    },
    "separation": {
      "count": 22198,
      "count_Z2_120": 7040,
      "max_n": 842,
      "max_z": 318,
      "touch_n_max": false,
      "touch_z_max": false
    },
    "shape": [
      349,
      1499
    ]
  },
  "lambda0_mirror_max_abs_MeV": 0.0,
  "lambda=0.0": {
    "combinations": 62001,
    "fissility_screen": {
      "count": 31995,
      "count_Z2_120": 11090,
      "max_n": 250,
      "max_z": 250,
      "touch_n_max": true,
      "touch_z_max": true
    },
    "separation": {
      "count": 31995,
      "count_Z2_120": 11090,
      "max_n": 250,
      "max_z": 250,
      "touch_n_max": true,
      "touch_z_max": true
    },
    "shape": [
      249,
      249
    ]
  },
  "lambda=0.25": {
    "combinations": 62001,
    "fissility_screen": {
      "count": 23440,
      "count_Z2_120": 10115,
      "max_n": 250,
      "max_z": 250,
      "touch_n_max": true,
      "touch_z_max": true
    },
    "separation": {
      "count": 23440,
      "count_Z2_120": 10115,
      "max_n": 250,
      "max_z": 250,
      "touch_n_max": true,
      "touch_z_max": true
    },
    "shape": [
      249,
      249
    ]
  },
  "lambda=0.5": {
    "combinations": 62001,
    "fissility_screen": {
      "count": 15655,
      "count_Z2_120": 9111,
      "max_n": 250,
      "max_z": 214,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "separation": {
      "count": 15655,
      "count_Z2_120": 9111,
      "max_n": 250,
      "max_z": 214,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "shape": [
      249,
      249
    ]
  },
  "lambda=0.75": {
    "combinations": 62001,
    "fissility_screen": {
      "count": 10901,
      "count_Z2_120": 8039,
      "max_n": 250,
      "max_z": 167,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "separation": {
      "count": 11051,
      "count_Z2_120": 8039,
      "max_n": 250,
      "max_z": 176,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "shape": [
      249,
      249
    ]
  },
  "lambda=1.0": {
    "combinations": 62001,
    "fissility_screen": {
      "count": 7705,
      "count_Z2_120": 6884,
      "max_n": 250,
      "max_z": 140,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "separation": {
      "count": 8037,
      "count_Z2_120": 6884,
      "max_n": 250,
      "max_z": 152,
      "touch_n_max": true,
      "touch_z_max": false
    },
    "shape": [
      249,
      249
    ]
  }
}
```
