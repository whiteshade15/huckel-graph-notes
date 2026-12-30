"""Bornes superieures par relaxation lineaire (valables pour le cristal infini : une moyenne sur les translations reste admissible),
contraintes : liaisons, cycles impairs de longueur 5 et 7 ; puis autres supermailles ; puis bikitaite avec Al dans l'orbite de 8 seulement."""
import json,sys,os,itertools
import numpy as np
from scipy.optimize import linprog
from mailles import opt
from controle import *
from section5 import d
def cyc(N,L):
    out=set()
    for i in range(len(N)):
        o=(i,0,0,0)
        def rec(ch):
            for v in voisins(N,ch[-1]):
                if v==o:
                    if len(ch)==L: out.add(tuple(sorted(x[0] for x in ch)))
                elif len(ch)<L and v not in ch and v[0]>=i: rec(ch+[v])
        rec([o])
    return out
def lp(k,r):
    x=d(k); N=[[(j,tuple(t)) for j,t in y] for y in x['voisins']]; n=len(N); C=[((i,j),1) for i in range(n) for j,_ in N[i]]
    C+=[(tuple(v[0] for v in c),1 if r=='T' else 2) for c in cycles5(N)]+[(c,3) for c in cyc(N,7)]
    A=np.zeros((len(C),n)); 
    for q,(c,_) in enumerate(C):
        for v in c: A[q,v]+=1
    return -linprog([-1]*n,A_ub=A,b_ub=[b for _,b in C],bounds=[(0,1)]*n).fun
for k,r in (('BEA','T'),('DDR','T'),('MOR','L'),('FER','L'),('MFI','L'),('MEL','L')): print('LP',k,r,round(lp(k,r),4),flush=True)
for k,r,H in (('BEA','T',(2,2,1)),('BEA','T',(1,2,2)),('DDR','T',(1,1,2)),('FER','L',(1,1,4)),('MFI','L',(1,1,2)),('MFI','L',(2,1,1)),('MEL','L',(1,1,2))): print(k,r,H,opt(d(k),H,r,9),flush=True)
x=d('BIK'); r=controle(x); big=max(r[10],key=len); print('BIK : contenu des anneaux de 5 en sites de l\'orbite de 8 :',Counter(sum(v[0] in big for v in c) for c in r[9]))
