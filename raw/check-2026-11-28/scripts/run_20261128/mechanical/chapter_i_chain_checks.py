"""Exact finite integer checks of the Chapter I chain formulas.

The general arguments are in OMITTED_CHAPTER_I.md. These finite checks cover
the listed tuples/degrees only, with no scan or source-text verdict.
"""
from __future__ import annotations
import itertools
import json
from collections import Counter
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path


def clean(chain):
    return Counter({s:a for s,a in chain.items() if a})


def add(*parts):
    out=Counter()
    for scale,chain in parts:
        for s,a in chain.items():
            out[s]+=scale*a
    return clean(out)


def basis(s):
    return Counter({s:1})


def linear(function, chain):
    return add(*[(a,function(s)) for s,a in chain.items()])


def boundary(s):
    if len(s)<=1:
        return Counter()
    return add(*[((-1)**i,basis(s[:i]+s[i+1:])) for i in range(len(s))])


def sort_map(s):
    if len(set(s))<len(s):
        return Counter()
    inversions=sum(s[i]>s[j] for i in range(len(s)) for j in range(i+1,len(s)))
    return Counter({tuple(sorted(s)):(-1)**inversions})


@lru_cache(None)
def homotopy(s):
    if len(s)==1:
        return Counter()
    z=add((1,basis(s)),(-1,sort_map(s)),(-1,linear(homotopy,boundary(s))))
    return Counter({(min(s),)+t:a for t,a in z.items()})


def left_map(s):
    return basis(s)


def right_map(s):
    return basis(tuple(v+3 for v in s))


def prism(s):
    return add(*[((-1)**h,basis(s[:h+1]+tuple(v+3 for v in s[h:]))) for h in range(len(s))])


def cocycle(s):
    """A generic coboundary, as a formal linear combination of c-components."""
    return add(*[((-1)**i,basis(s[:i]+s[i+1:])) for i in range(len(s))])


def g(I,J):
    return cocycle(I+tuple(j+3 for j in J))


def main():
    vertices=range(3)
    counts=Counter()
    for degree in range(5):
        for s in itertools.product(vertices,repeat=degree+1):
            ds=boundary(s)
            assert not linear(boundary,ds),("boundary_square",s)
            counts["boundary_square"]+=1
            assert linear(boundary,sort_map(s))==linear(sort_map,ds),("sort_chain_map",s)
            assert linear(sort_map,sort_map(s))==sort_map(s),("sort_projector",s)
            counts["sort_chain_map"]+=1
            counts["sort_projector"]+=1
            lhs=add((1,linear(boundary,homotopy(s))),(1,linear(homotopy,ds)))
            assert lhs==add((1,basis(s)),(-1,sort_map(s))),("cone_homotopy",s,lhs)
            assert all(set(t)<=set(s) for t in homotopy(s)),("carrier",s)
            counts["cone_homotopy"]+=1
            counts["cone_carrier"]+=1
            lhs=add((1,linear(boundary,prism(s))),(1,linear(prism,ds)))
            assert lhs==add((1,right_map(s)),(-1,left_map(s))),("refinement_prism",s)
            counts["refinement_prism"]+=1
    for n in range(1,5):
        for p in range(n):
            for I in itertools.product(vertices,repeat=p+1):
                for J in itertools.product(vertices,repeat=n-p+1):
                    vertical=add(*[((-1)**(p+b),g(I,J[:b]+J[b+1:])) for b in range(len(J))])
                    if p==0:
                        expected=cocycle(tuple(j+3 for j in J))
                        name="mixed_first_endpoint"
                    else:
                        expected=add(*[((-1)**a,g(I[:a]+I[a+1:],J)) for a in range(len(I))])
                        name="mixed_interior"
                    assert vertical==expected,(name,n,p,I,J)
                    counts[name]+=1
        for I in itertools.product(vertices,repeat=n+1):
            for J in itertools.product(vertices,repeat=1):
                horizontal=add(*[((-1)**a,g(I[:a]+I[a+1:],J)) for a in range(len(I))])
                expected=add(((-1)**n,cocycle(I)))
                assert horizontal==expected,("mixed_last_endpoint",n,I,J)
                counts["mixed_last_endpoint"]+=1
    root=Path(__file__).resolve().parents[3]
    out=root/"run_20261128/notes_support"
    out.mkdir(parents=True,exist_ok=True)
    report=dict(utc=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        author="GPT-6 Astra Pro; effort not exposed; FAC-20261128-01; mechanical-support subagent",
        arithmetic="exact integer counters; zero coefficients removed only as arithmetic equality",
        tuple_scope="All ordered tuples, including repeated vertices, over {0,1,2}, degrees0-4; prism second copy shifted by+3.",
        mixed_scope="Degrees1-4, all ordered I/J tuples over {0,1,2}, with tau(j)=j+3; generic coboundaries represented by formal integer c-coefficients.",
        general_proof="run_20261128/notes_support/OMITTED_CHAPTER_I.md, FAC-NOTE-I-OM33,OM35,OM36,OM54",
        checks=dict(counts),total_exact_identity_checks=sum(counts.values()),failures=0,
        claim_scope="Finite exact computation supporting the separately written general proofs; no untested degree is certified by enumeration.")
    (out/"CHAPTER_I_CHAIN_CHECKS.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))


if __name__=="__main__":
    main()
