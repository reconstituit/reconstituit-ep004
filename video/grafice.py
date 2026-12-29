"""Graficele ep. 004: cifre și hărți din fapte (research/fapte.md); totul se mișcă, nimic nu imită o alertă, un jurnal TV sau un document oficial."""
import math,random
from gfx import *
from gfx import _G
def fundal(c,a=.0): rect(c,0,0,W,H,(.035,.045,.06),a)
def nota(c,s,t,a0=.6): text(c,s,W/2,H-60,40,GREY,eo(pr(t,a0,.4)),MD,"c",1)
def titlu(c,s,t,y=250,z=84,a0=.1,col=INK): text(c,s,W/2,y,z,col,eo(pr(t,a0,.35)),B,"c",4)
def rasuflare(t,f=2.2): return .5+.5*math.sin(t*f)
def oras(c,P,lon,lat,s,t,dx=24,dy=-14,z=44,col=INK,al="l",pc=ORG):
    x,y=P(lon,lat); pin(c,x,y,t,pc,9); text(c,s,x+dx,y+dy,z,col,eo(t*2.5),SB,al)
RO={"ROU":(.95,.62,.30)}
def _bg(c,t):
    for i in range(9): y=(i*140+t*9)%(H+140)-70; line(c,0,y,W,y,(.5,.6,.7),.05,1)
def galati(c,t,d,T):
    q=at(T,"a06","mai.",2.); text(c,"29 MAI 2026",W/2,470,190,INK,eo(t/.3),B,"c",8); line(c,W/2-420,520,W/2+420,520,ORG,1,6,eo(pr(t,.2,.6))); text(c,"GALAȚI",W/2,650,120,ORG,eo(pr(t,.5,.35)),B,"c",16); nota(c,"cronologia: Ministerul Apărării Naționale",t,1.0)
def unapunct(c,t,d,T):
    _bg(c,t); u=eo(t/d); P=cam((28.6+.15*u,45.7-.1*u),430+30*u,.5,.52); harta(c,P,"ro",{"ROU":(.95,.62,.30),"UKR":(.40,.52,.66)},eo(t/.35)); oras(c,P,28.05,45.43,"Galați",t-.2,-24,-14,54,al="r")
    k=eo(pr(t,.7,1.5)); a,b=P(29.3,46.35),P(28.05,45.43); x,y=a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k; line(c,*a,x,y,RED,.7,5); circ(c,x,y,12+4*rasuflare(t,9),RED,1); q=at(T,"a07","una",2.1); text(c,"UNA SINGURĂ",W/2,H-150,120,INK,eo(pr(t,q-.1,.3)),B,"c",6); nota(c,"traseul din hartă e schematic",t,1.2)
def judete(c,t,d,T):
    _bg(c,t); q=at(T,"b04","14",0.) if False else .1
    for i in range(42):
        x,y=330+(i%14)*97,330+(i//14)*110; on=i in(3,8,9,15,17,20,22,26,27,30,33,36,38,41); n=sorted((3,8,9,15,17,20,22,26,27,30,33,36,38,41)).index(i) if on else 0; k=eo(pr(t,.05+n*.05,.2)) if on else 0; rect(c,x-36,y-40,72,80,(.17,.21,.26),.9); rect(c,x-36,y-40,72,80,ORG,k)
    text(c,"14 JUDEȚE",W/2,250,110,INK,eo(t/.25),B,"c",5)
    for s,x in((0,760),(1,1160)): y=880-40*eo(pr(t,.5,1.4))-8*math.sin(t*1.6+s); k=eo(pr(t,.4+.2*s,.4)); circ(c,x,y-70,56,INK,.95*k); line(c,x,y-14,x,y+50,INK,.8*k,3); rect(c,x-12,y+50,24,24,ORG,k)
    text(c,"2 baloane meteorologice",W/2,H-54,52,ORG,eo(pr(t,.8,.3)),SB,"c",1)
def punct2(c,t,d,T):
    _bg(c,t); u=(t*.8)%1; [circ(c,W/2,H/2,130*i,(.5,.7,.6),.25,2) for i in(1,2,3)]; g=t*1.7; line(c,W/2,H/2,W/2+390*math.cos(g),H/2+390*math.sin(g),(.5,.85,.65),.6,4); x,y=W/2+190,H/2-120; circ(c,x,y,11,ORG,.5+.5*rasuflare(t,7)); text(c,"?",x+34,y+22,110,INK,eo(pr(t,.3,.3))); text(c,"mesajul a plecat primul",W/2,H-150,76,INK,eo(pr(t,1.0,.3)),SB,"c",1)
def harta_sulina(c,t,d,T):
    _bg(c,t); u=eo(t/d); P=cam((29.55,45.12),1500+150*u,.52,.5); harta(c,P,"ro",{"ROU":(.95,.62,.30)},1.); oras(c,P,29.65,45.16,"Sulina",t,-24,-18,58,al="r"); 
    for i in range(3): x,y=P(29.86+.07*i,45.12-.05*i+.02*(i%2)); k=eo(pr(t,.3+.35*i,.3)); c.new_path(); c.move_to(x-34,y); c.line_to(x+34,y); c.line_to(x+24,y+15); c.line_to(x-26,y+15); c.close_path(); c.set_source_rgba(*INK,k); c.fill(); circ(c,x,y-2,16+22*((t*.9+i*.3)%1),RED,k*(1-((t*.9+i*.3)%1)),4)
    text(c,"3 NAVE COMERCIALE",W/2,H-140,110,INK,eo(pr(t,1.0,.3)),B,"c",5); nota(c,"18 decembrie 2026 · poziții schematice",t,1.2)
def alerte(c,t,d,T):
    _bg(c,t); n=min(13,int(13*pr(t,.5,2.)+.01)); text(c,str(n),W/2,640,470,ORG,eo(t/.2),B,"c"); text(c,"ALERTE",W/2,790,120,INK,eo(pr(t,.3,.3)),SB,"c",16); text(c,"26–29 decembrie",W/2,230,76,INK,eo(t/.3),MD,"c",2)
def harta_radar(c,t,d,T):
    _bg(c,t); u=eo(t/d); P=cam((22.5,49.2-.4*u),52+3*u,.5,.5); harta(c,P,"eu",{"ROU":(.95,.62,.30),"POL":(.95,.62,.30),"RUS":(.42,.30,.30)},eo(t/.35))
    for lon,lat,s,w in((19.4,52.2,"POLONIA","din"),(25.1,45.9,"ROMÂNIA","și")): x,y=P(lon,lat); [circ(c,x,y,24+95*((t*.6+i*.5)%1),INK,.55*(1-((t*.6+i*.5)%1)),3) for i in(0,1)]; text(c,s,x,y+92,52,INK,eo(pr(t,.8,.3)),B,"c",3)
    nota(c,"declarația SVR, serviciul rus de informații, 28 decembrie 2026",t,.5)
def daca(c,t,d,T): text(c,"DACĂ",W/2,600,360,ORG,eo(t/.25),B,"c",16); text(c,"NATO ar ataca Rusia",W/2,720,74,INK,eo(pr(t,.4,.3)),MD,"c",2)
def daca2(c,t,d,T): text(c,"DACĂ",W/2,H/2+40,330*(1+.04*rasuflare(t,3)),ORG,1.,B,"c",16)
def doua(c,t,d,T):
    q=at(T,"c08","„sigur",3.2); x=W/2+(-430 if t<q else 430); k=eo(pr(t,.2,.3)); line(c,W/2,300,W/2,780,INK,.4*k,3); text(c,"VINE",W/2-430,560,210,INK if t<q else GREY,k,B,"c",5); text(c,"SIGUR NU",W/2+430,560,150,INK if t>=q else GREY,eo(pr(t,.5,.3)),B,"c",4)
    for X,a in((W/2-430,.9),(W/2+430,q+.2)): line(c,X-250,500,X+250,500,RED,1,12,eo(pr(t,a,.35)))
def sase(c,t,d,T): k=eo(t/.3); text(c,"PRIMELE",W/2,330,110,INK,k,SB,"c",16); text(c,"6",W/2,740,520*(1+.02*rasuflare(t,6.28)),ORG,k,B,"c"); text(c,"MINUTE",W/2,880,130,INK,eo(pr(t,.2,.3)),B,"c",16)
def sirene(c,t,d,T):
    text(c,"15 SUNETE SCURTE",W/2,330,120,INK,eo(t/.25),B,"c",5)
    for i in range(15): k=eo(pr(t,.15+i*.19,.1)); x=W/2-7*104+i*104; h=150*k*(.8+.2*rasuflare(t+i,9)); rect(c,x-34,620-h,68,2*h,ORG if k>0 else GREY,.95*k+.12)
    text(c,"alarma aeriană",W/2,H-150,70,ORG,eo(pr(t,1.4,.3)),SB,"c",2); nota(c,"semnalul oficial, după fiipregatit.ro",t,1.6)
def adapost(c,t,d,T):
    q=at(T,"d04","Dacă",2.9); text(c,"1",420,560,300,ORG,eo(pr(t,.5,.3))); text(c,"ADĂPOST",600,520,150,INK,eo(pr(t,.6,.3)),B,tr=4); text(c,"dacă ajungi",604,590,60,GREY,eo(pr(t,.8,.3)),MD); text(c,"2",420,880,300,ORG,eo(pr(t,q,.3))); text(c,"ÎNĂUNTRU",600,840,150,INK,eo(pr(t,q+.1,.3)),B,tr=4); text(c,"departe de geamuri",604,910,60,GREY,eo(pr(t,q+.5,.3)),MD); text(c,"sfatul oficial: DSU, fiipregatit.ro",W/2,240,44,GREY,eo(pr(t,.2,.3)),MD,"c",1)
def trei(c,t,d,T): text(c,"3",W/2,720,560,ORG,eo(t/.15),B,"c"); text(c,"MINUTE",W/2,860,110,INK,eo(pr(t,.1,.2)),SB,"c",16)
def cinci(c,t,d,T): text(c,"5",W/2,720,600,RED,eo(t/.12),B,"c")
def hartie(c,t,d,T):
    _bg(c,t); v=int(6558*eo(pr(t,.1,1.6))); text(c,fmt(v),W/2,620,400,INK,eo(t/.2),B,"c",4); text(c,"ADĂPOSTURI, PE HÂRTIE",W/2,750,90,ORG,eo(pr(t,.6,.3)),SB,"c",6); nota(c,"IGSU, 6 noiembrie 2026",t,.9)
def o_mie(c,t,d,T):
    _bg(c,t); k=eo(pr(t,.6,1.6)); x0,w=260,1400; rect(c,x0,470,w,120,(.20,.24,.29),1); rect(c,x0,470,w*1042/6558,120,ORG,1); rect(c,x0,470,w*(1-(1-1042/6558)*k),120,INK,.18*(1-k)); text(c,"1.042",x0,430,190,ORG,eo(t/.25)); text(c,"complet funcționale",x0+470,425,70,INK,eo(pr(t,.3,.3)),SB); text(c,"din 6.558",x0+w,680,64,GREY,eo(pr(t,.6,.3)),MD,"r"); nota(c,"IGSU, 6 noiembrie 2026",t,.9)
def ore24(c,t,d,T): k=pr(t,.3,2.2); text(c,"24",W/2,640,460,INK,eo(t/.2),B,"c"); text(c,"DE ORE",W/2,780,120,ORG,eo(pr(t,.2,.3)),SB,"c",14); line(c,W/2-420,850,W/2+420,850,(.3,.34,.4),1,10); line(c,W/2-420,850,W/2+420,850,ORG,1,10,k)
def plati(c,t,d,T): text(c,"PLĂȚILE AU MERS",W/2,520,170,INK,eo(pr(t,.6,.3)),B,"c",5); line(c,W/2-520,570,W/2+520,570,GRN,1,8,eo(pr(t,.8,.6))); text(c,"banca centrală avea un plan făcut dinainte",W/2,670,62,ORG,eo(pr(t,1.2,.3)),MD,"c",1); nota(c,"Kiev, 2022",t,.4)
def asediu(c,t,d,T): text(c,"STAREA DE ASEDIU",W/2,430,170,INK,eo(pr(t,.5,.3)),B,"c",5); [ (circ(c,W/2-430,y-22,13,ORG,eo(pr(t,a,.3))),text(c,s,W/2-390,y,68,INK if i else ORG,eo(pr(t,a,.3)),SB)) for i,(s,y,a) in enumerate((("decretul președintelui",600,1.6),("semnătura premierului",700,3.0)))]
def cinci_zile(c,t,d,T): text(c,"CEL MULT",W/2,330,80,GREY,eo(t/.3),SB,"c",10); text(c,"5 ZILE",W/2,600,300,ORG,eo(pr(t,.2,.3)),B,"c",6); text(c,"votul Parlamentului",W/2,730,84,INK,eo(pr(t,1.2,.3)),SB,"c",2)
def stingere(c,t,d,T): text(c,"22:00 – 07:00",W/2,570,260,INK,eo(pr(t,.4,.3)),B,"c",6); text(c,"Kiev, din prima seară",W/2,690,72,ORG,eo(pr(t,.8,.3)),SB,"c",2)
def art5(c,t,d,T): text(c,"ARTICOLUL 5",W/2,300,110,ORG,eo(t/.25),B,"c",8); text(c,"un atac asupra unuia",W/2,520,120,INK,eo(pr(t,.4,.3)),SB,"c",2); text(c,"e un atac asupra tuturor",W/2,670,120,INK,eo(pr(t,1.6,.3)),SB,"c",2)
def art5b(c,t,d,T): text(c,"fiecare ajută",W/2,480,130,INK,eo(pr(t,.6,.3)),SB,"c",2); text(c,"așa cum crede că e nevoie",W/2,640,130,ORG,eo(pr(t,1.6,.3)),SB,"c",2); nota(c,"Tratatul Atlanticului de Nord, art. 5",t,1.)
def mult(c,t,d,T): q=at(T,"g07","puțin.",2.); text(c,"MULT",W/2-420,590,240,INK,eo(pr(t,.3,.3)),B,"c",5); text(c,"PUȚIN",W/2+420,590,240,ORG,eo(pr(t,q-.2,.3)),B,"c",5); line(c,W/2,380,W/2,680,INK,.4,3)
def data(c,t,d,T): text(c,"O SINGURĂ DATĂ",W/2,440,150,INK,eo(pr(t,.2,.3)),B,"c",5); text(c,"după 11 septembrie 2001",W/2,600,90,ORG,eo(pr(t,1.5,.3)),SB,"c",2)
def harta_nato(c,t,d,T):
    _bg(c,t); u=eo(t/d); P=cam((25.,45.9),118+8*u,.36,.52); harta(c,P,"ro",RO,1.); q=at(T,"g09","5",5.6) if False else 3.6; text(c,"1.500",1180,470,230,INK,eo(pr(t,1.6,.3)),B,tr=2); text(c,"militari aliați, 2025",1186,550,58,ORG,eo(pr(t,1.8,.3)),SB)
    for i in range(30): g=i*2.4; r=30+math.sqrt(i)*30; x,y=P(25.,45.9); k=eo(pr(t,.6+i*.05,.3)); circ(c,x+r*math.cos(g)*1.5,y+r*math.sin(g),7,INK,k)
def lege(c,t,d,T): text(c,"ARMATA REDEVINE OBLIGATORIE LA",W/2,300,70,GREY,eo(t/.3),SB,"c",4); [text(c,s,W/2,480+i*150,130,ORG if i==2 else INK,eo(pr(t,.1+i*.7,.3)),B,"c",5) for i,s in enumerate(("MOBILIZARE","RĂZBOI","STARE DE ASEDIU"))]; nota(c,"Legea 446/2006, art. 3",t,.6)
def varsta(c,t,d,T): text(c,"20 – 35",W/2,610,380,INK,eo(pr(t,.5,.3)),B,"c",6); text(c,"DE ANI, BĂRBAȚI APȚI",W/2,740,84,ORG,eo(pr(t,1.0,.3)),SB,"c",5); nota(c,"Legea 446/2006, art. 3 alin. (5), forma în vigoare în 2026",t,.9)
def vechi(c,t,d,T): text(c,"VECHI",W/2,540,300,RED,eo(pr(t,.25,.25)),B,"c",10); text(c,"din altă țară",W/2,670,90,INK,eo(pr(t,1.1,.3)),SB,"c",2)
def false34(c,t,d,T): n=int(34*eo(pr(t,.8,2.4))); text(c,str(n),W/2,620,430,ORG,eo(t/.25),B,"c"); text(c,"INFORMAȚII FALSE ÎN 14 ORE",W/2,760,90,INK,eo(pr(t,.6,.3)),SB,"c",4); nota(c,"Ucraina, 24 februarie 2022, numărate de verificatori",t,1.)
def ore72(c,t,d,T): text(c,"72",W/2,650,520,INK,eo(t/.2),B,"c"); text(c,"DE ORE",W/2,800,130,ORG,eo(pr(t,.2,.3)),SB,"c",16)
def inapoi(c,t,d,T):
    k=eo(pr(t,.2,1.3)); m=58+(52-58)*k-240*0; circ(c,W/2,H/2,330,(0,0,0),.35); ceasf(c,W/2,H/2,320,1,58-6*k-60*3*math.sin(math.pi*k)*0,1.)
