"""Section 5 : optimum/borne sur supermailles (bornes INFERIEURES du cristal infini) ; bikitaite : Al alterne dans les chaines de l'orbite de 8"""
import json,sys,glob
from collections import Counter
from mailles import opt
from controle import *
R='../scripts/donnees/'; S=sys.argv[1]
def d(k):
    for f in (f'{S}/{k}.json',R+k+'-T.json',R+k+'-L.json'):
        if os.path.exists(f): return json.load(open(f))
if __name__=="__main__":
  for k,r,HH in (('BEA','T',((1,1,1),(2,1,1),(1,1,2))),('DDR','T',((1,1,1),(2,1,1))),('MOR','L',((1,1,1),(1,1,2),(1,1,3),(2,1,1))),('FER','L',((1,1,1),(1,1,2),(1,2,1),(2,1,2),(1,2,2))),('MFI','L',((1,1,1),)),('MEL','L',((1,1,1),))):
    for H in HH: print(k,r,H,opt(d(k),H,r,8),flush=True)
