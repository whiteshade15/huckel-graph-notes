exec(open('oa.py').read().split("w=g('https")[0])
for d in ['10.5281/zenodo.25141035','10.5281/zenodo.25640402','10.1016/s0003-2670(01)80632-2','10.1016/S0003-2670(00)88826-1','10.1016/S0003-2670(00)88648-1','10.18388/abp.2004_3529','10.1016/0167-8396(91)90048-G','10.1007/BF02432004','10.1016/s0187-893x(14)70560-9','10.1071/CH9701749','10.1016/S0006-3495(93)81033-6','10.1216/RMJ-1985-15-1-75']:
    w=g('https://api.openalex.org/works/doi:'+d)
    if w:print('*',d,w['title'],w['publication_year'],[a['author']['display_name'] for a in w['authorships']],(w.get('open_access')or{}).get('oa_url'),'\n   ',ab(w)[:1800],flush=True)
for q in ['theory of titration curves Meites Goldman','locations of inflection points on titration curves mixture weak acids','Jung buffer capacity Zenodo exact theorem maxima','heat capacity number of peaks number of energy levels finite system theorem','number of modes variance exponential family log partition finite support cumulant sign changes']:
    r=g('https://api.openalex.org/works?per-page=15&search='+urllib.parse.quote(q));print('##',q)
    for x in r.get('results',[]):print('  ',x['publication_year'],x['title'],x['doi'])
