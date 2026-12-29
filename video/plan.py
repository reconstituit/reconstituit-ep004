"""Planul de cadre al ep. 004. Felurile și sintaxa: core/montaj/dsl.py, tl.py."""
import dsl
T="""
a01 | a01_oras; a_bloc@telefoanele~left
a02 | a02_om~in
a03 | a_telefon
a04 | a_geam~in
a05 | a_ceas~in
a06 | g:galati; b07_spital@doi~right*3.0
a07 | g:unapunct
a08 | a_bloc~in*1.5!fog; b12_patru@legile~up
a09 | a09_scara~up; e_adapost@și~right
a10 | a01_oras~left*2.0
a11 | a_lacat~in
a12 | a_lacat~in*2.6
b01 | b_borcan; b_borcan+2.7~in*2.4
b02 | b02_dumitru~in
b03 | b_flori
b04 | b04_balon~up; g:judete@erau
b05 | g:punct2
b06 | b_irina
b07 | b07_spital~in; b_irina+2.7~right*2.0
b08 | b_radu
b09 | b09_radu2~in
b10 | b_tata
b11 | b_tata~in*2.0
b12 | b12_patru~in*1.5
b13 | a09_scara~in*1.5
c01 | c08_masa~right
c02 | c02_mal~right!fog
c03 | c03_nava~in; g:harta_sulina@dronele
c04 | g:alerte; c02_mal@tulcea~left*2.0!fog
c05 | g:harta_radar; g:daca+4.5
c06 | g:daca2; c02_mal@acel~in*4.5!fog
c07 | g01_palat~in; c08_masa+3.6~left*2.5!dust
c08 | g:doua; a01_oras@și~right*3.0
c09 | g:sase; a_ceas+3.4~right*5.0
d01 | a_bloc~right*3.0!rain
d02 | a02_om~left*1.0; d02_sirena@apoi; g:sirene@15
d03 | d03_hol; a09_scara@4~down*2.0; d03_hol@sau~in*2.5
d04 | g:adapost; a_geam+4.7~right*2.0
d05 | d05_balcon~in
d06 | d06_borcan2
d07 | d06_borcan2~in*2.0
d08 | g:trei
d09 | d09_scara2; d09_scara2@pături~in*2.6
d10 | g:cinci
d11 | d11_cheie~in
e01 | e01_usa
e02 | e_adapost~left*1.0!dust; e06_inauntru@o~right
e03 | g:hartie; e_adapost+3.0~left*5.0!dust
e04 | g:o_mie
e05 | g:ore24
e06 | e06_inauntru~in*2.4!dust
e07 | e07_metrou~left; e07_metrou@cu~in*2.5
e08 | e07_metrou~right*4.0
e09 | e06_inauntru~up*4.0!dust
e10 | e_adapost~in*3.0!dust; e10_canapea@dumitru
f01 | f01_dim~up
f02 | f02_coada~right; f02_farmacie@la#3~left!snow
f03 | f03_baxuri; f03_raft@în~in
f04 | f03_raft~right*2.0
f05 | f02_farmacie~in*2.0!snow
f06 | f06_card; g:plati@banca
f07 | f06_card~in*2.0
f08 | f08_da; f08_da+2.8~in*2.6
g01 | g01_palat~left*2.0
g02 | g:asediu; g:cinci_zile@apoi
g03 | g:stingere; g03_strada@voie~in!rain
g04 | g04_carte; g04_carte@toată~in*2.5
g05 | g:art5; g04_carte+3.3~right*6.0
g06 | g:art5b
g07 | g:mult
g08 | g:data; g04_carte@pentru~left*4.0
g09 | g:harta_nato; g10_tren@și~right
g10 | g10_tren~in*2.5; g03_strada+2.9~left*2.0!rain
h01 | h01_usa~in
h02 | b09_radu2~right*2.0
h03 | h01_usa~right*2.0; g:lege@la; b09_radu2@redevine~left*4.0
h04 | g:varsta; b_radu@și~in*2.0
h05 | b07_spital~left*5.0; b_tata@singurul~right*4.0
h06 | j03_tata~in; j03_tata+3.4~right*2.0
h07 | h07_van~in!rain
h08 | b_radu~left*3.5
h09 | h09_trepte~in
h10 | h09_trepte~in*1.5
h11 | h09_trepte~right*2.5
h12 | h12_covrig
i01 | i01_bezna~in
i02 | i02_telefon; i02_telefon@coloane~in*2.0
i03 | i02_telefon~left*3.2
i04 | a_bloc~left*4.0!rain; b12_patru@și~right*3.0
i05 | i05_fuga; i05_fuga+2.6~in*2.2
i06 | i06_irina
i07 | i06_irina~in*1.8
i08 | i09_lupa
i09 | i09_lupa~in*2.5
i10 | i02_telefon~in*4.2; g:vechi@filmulețul
i11 | g:false34; i09_lupa@verificatorii~left*3.6
i12 | i12_liniste; i01_bezna@și~right*2.0
i13 | i12_liniste~in*3.0
j01 | j01_irina3
j02 | j02_apa; j02_subsol@dumitru~in
j03 | j03_tata~left*3.6
j04 | b12_patru~in*5.0
j05 | g:ore72
j06 | j02_subsol~right*2.0; k05_rucsac+3.5~left*3.0
k01 | g:inapoi
k02 | a_bloc~in*6.0!rain; a02_om@aceleași~in*3.5
k03 | f01_dim~in*2.0
k04 | j02_subsol~left*4.0
k05 | k05_rucsac
k06 | k13_vecini~left
k07 | k07_cui~in
k08 | k08_coboara
k09 | k10_doi
k10 | k10_doi~in*1.6
k11 | k07_cui~in*2.0
k12 | a01_oras~up*4.6
k13 | k13_vecini~in*1.5; j02_subsol@cu#2~in*6.0
k14 | a_ceas~left*2.6
k15 | k07_cui~in*4.0
T | a_lacat~in*4.0
Z | g:end2
"""
S,ORDINE=dsl.citeste(T); ORDINE=[k for k in ORDINE if k not in("T","Z")]
S["T"][0][3]["title"]=("PRIMELE 72 DE ORE","dacă România ar fi atacată")
TITLU_DUPA="a12"; CAPITOLE=["b01","c01","d01","e01","f01","g01","h01","i01","j01","k01"]; GAP=.42; LEAD=.6
PAUSE=dict(a03=.6,a04=1.2,a05=.8,a11=.5,a12=.9,b03=.7,b11=.8,b13=1.4,c06=.9,c08=.9,c09=1.5,d07=.6,d08=.5,d10=.5,d11=1.1,e06=1.0,e08=.9,e09=1.6,e10=1.6,f04=.8,f08=1.6,g07=.8,g10=1.5,h02=.8,h08=.9,h09=.9,h10=1.1,h11=1.2,h12=1.8,i03=.4,i07=.6,i09=.9,i13=1.7,j04=1.2,j06=1.6,k01=.8,k09=.7,k10=.8,k11=1.5,k13=1.0,k14=.9,k15=1.8)
REAL={"a01","a02","a03","a04","a05","a06","a07","b04","b05","c02","c03","c04","c05","c06","c07","e03","e04","e05","e07","e08","f05","f06","f07","g02","g03","g04","g05","g06","g07","g08","g09","h03","h04","h05","h06","h07","i11","j06","k14"}
DIALOG={"b03","b07","b09","b11","d07","h02","h10","h11","i03","i07","i09","k09","k10","k11"}
def lab(k,kind,id_):
    if k in("T","Z") or kind=="g": return {}
    return {"lab":"DIALOG INVENTAT" if k in DIALOG else "RECONSTITUIRE" if k in REAL else "SCENARIU"}
D=lambda k,i,**o: [S[k][i][3].update(o)]
D("a01",0,date="29 MAI 2026 · 01:52"); D("d01",0,date="SCENARIU · PRIMA NOAPTE"); D("f01",0,date="PRIMA ZI"); D("h01",0,date="A DOUA ZI"); D("i01",0,date="A DOUA NOAPTE"); D("j01",0,date="A TREIA ZI")
D("b04",0,date="15 DECEMBRIE 2026"); D("c03",0,date="18 DECEMBRIE 2026")
BG=dict(daca2="c08_masa",galati="a01_oras",unapunct="",judete="",punct2="",harta_sulina="",alerte="",harta_radar="",daca="c08_masa",doua="c02_mal",sase="a_ceas",sirene="d02_sirena",adapost="a_bloc",trei="a09_scara",cinci="a_lacat",hartie="",o_mie="",ore24="e_adapost",plati="f06_card",asediu="g01_palat",cinci_zile="c08_masa",stingere="g03_strada",art5="g04_carte",art5b="g04_carte",mult="g10_tren",data="g04_carte",harta_nato="",lege="g04_carte",varsta="h01_usa",vechi="i02_telefon",false34="i02_telefon",ore72="f01_dim",inapoi="a_ceas",end2="a_bloc")
MUZICA=[("heist","a01",-.2,"T",4.4,.05,3.,1),("memory_piano","b06",0,"b11",1.6,2.,3.,-1),("vault_run","d01",-.2,"d11",2.6,1.5,1.2,1),("memory_piano","h08",-.3,"h12",3.4,2.,3.,0),("heist","i02",-.2,"i07",-.2,1.2,.5,1),("memory_piano","j01",-.2,"j06",2.,2.,3.,0),("memory_piano","k07",0,"END",0,2.5,4.5,0)]
LOVITURI=[(("a04",.1),.32),(("a05",.1),.30),(("T",.45),.34),(("d08",.0),.24),(("d10",.0),.28),(("e09",1.2),.30),(("ore72",.1),.26),(("inapoi",.3),.26)]
AMBIANTE=[("oras","a01_oras",0,4.,-36),("vant","a_geam",-.2,2.,-30),("sirena","d02",1.2,5.5,-31),("valuri","c03_nava",0,3.,-33),("bubuit","e09",.9,3.,-27),("valuri","c02_mal",0,4.,-36),("vant","i01_bezna",0,2.6,-33)]
EFECTE=[("phone_line","a_telefon",0,-34),("tick","a_ceas",.2,-31),("money","b_borcan",.1,-29),("steel_door","a_lacat",.1,-29),("paper","b02_dumitru",.2,-33),("money","d06_borcan2",.1,-27),("steps_leaves","d09_scara2",0,-31),("cell_door","e01_usa",.1,-28),("raid_shouts","i05_fuga",0,-29),("steps_leaves","i05_fuga",0,-27),("car_gravel","b_radu",0,-38),("rain_soft","h07_van",0,-31),("tick","sase",.1,-31),("paper","g04_carte",.3,-32),("train_pass","g10_tren",0,-34),("snow_steps","f02_farmacie",0,-34),("money","d11_cheie",.6,-31),("tick","i09_lupa",.1,-35),("night_crickets","k07_cui",0,-37)]
