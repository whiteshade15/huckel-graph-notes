import json,urllib.request,urllib.parse,sys
def g(u):
    try:return json.load(urllib.request.urlopen(u,timeout=30))
    except Exception as e:print('ERR',u[:90],e);return {}
def ab(w):
    d=w.get('abstract_inverted_index') or {};L=sorted((p,k) for k,v in d.items() for p in v);return ' '.join(k for _,k in L)
w=g('https://api.openalex.org/works/doi:10.1080/10408340701266238')
if w:print(w['title'],w['publication_year'],[a['author']['display_name'] for a in w['authorships']],ab(w))
for q in ['buffer capacity maxima number polyprotic acid','number of inflection points titration curve polyprotic acid','inflexion points titration curves number theory','binding capacity maxima number of sites ligand cooperative','extrema of buffer capacity mixture of weak acids','rational Bezier variation diminishing derivative sign changes number of extrema','inflections rational Bezier function bound twice degree','buffer capacity modes sum of independent sites polynomial roots']:
    r=g('https://api.openalex.org/works?per-page=12&search='+urllib.parse.quote(q));print('##',q,r.get('meta',{}).get('count'))
    for x in r.get('results',[]):print('  ',x['publication_year'],x['title'],x['doi'])
