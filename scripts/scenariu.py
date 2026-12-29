"""Sursa unică a scenariului: capitol | vorbitor | R/S (real / scenariu) | text | ce se mișcă.
Vorbitori: N narator, D Dumitru, I Irina, R Radu, T tatăl, V o vecină. python3 scripts/scenariu.py -> voice/lines.json, plans/scenariu.md"""
import json, pathlib, re
C={"a":"Șase minute","b":"Omul cu cheia","c":"Cât de aproape","d":"Ora zero","e":"Ușa","f":"Coada","g":"Masa lungă","h":"Radu","i":"Noaptea a doua","j":"Ziua a treia","k":"Din nou"}
S="""
a|N|R|Unu și cincizeci și doi, noaptea. Telefoanele sună în tot orașul.|beznă; un ecran se aprinde; geamurile unui bloc prind lumină unul câte unul
a|N|R|Un om se uită la telefon. Crede că vine vântul.|o mână întoarce telefonul cu fața în jos
a|N|R|Se culcă la loc.|perna; perdeaua începe să tremure, un motor subțire, departe
a|N|R|Nu era vântul.|geamul vibrează; tăcere; lumina umple strada
a|N|R|Șase minute. Atât a avut Galațiul.|ceasul de perete, căzut, la două fără două minute
a|N|R|S-a întâmplat pe bune, pe douăzeci și nouă mai. Doi oameni au ajuns la spital.|ARHIVĂ, cu sursa
a|N|R|Drona era rusească. Și a fost una singură.|un singur punct pe o hartă neagră
a|N|S|De aici încolo, îți arătăm un scenariu. Blocul și oamenii sunt inventați. Legile și cifrele, nu.|se construiește blocul 3D, etaj cu etaj; apare eticheta „Scenariu”
a|N|S|E un bloc ca al tău. Zece etaje. Și un adăpost, la subsol.|camera coboară prin secțiunea blocului
a|N|S|Dacă, într-o noapte, ai avea și tu șase minute?|scara se întunecă, treaptă cu treaptă
a|N|S|Adăpostul e încuiat.|lacătul se leagănă
a|N|S|Cine are cheia?|TITLU pe lacăt
b|N|S|Cheia e la Dumitru, administratorul. O ține într-un borcan, printre șuruburi.|o mână cotrobăie în borcan
b|N|S|Dumitru e convins că nu vine niciun război.|el, din spate, udă florile din scară
b|D|S|Ne sperie degeaba. Data trecută erau baloane.|stropitoarea se oprește
b|N|R|Și are dreptate. Pe cincisprezece decembrie, paisprezece județe au primit alerta. Erau două baloane meteorologice.|două baloane trec printre nori, pe hartă se aprind județele
b|N|R|Mesajul plecase înainte să se știe ce e pe cer.|un punct pe un ecran devine balon
b|N|S|La patru stă Irina. Asistentă. Ea nu se ceartă cu nimeni.|halatul pe cuier, cheile pe masă
b|I|S|Nu știu dacă vine ceva. Știu că, dacă vine, eu sunt de gardă.|își leagă părul, se vede doar umbra
b|N|S|La doi, Radu. Șofer. Treizeci și patru de ani.|un șurub strâns sub o capotă
b|R|S|Nu e războiul nostru. Să ne lase în pace.|capota se închide
b|N|S|Și tatăl Irinei, care le aude pe toate și își vede de rebus.|creionul completează un pătrățel
b|T|S|Ce-o vrea Dumnezeu.|creionul se oprește
b|N|S|Patru oameni. Patru păreri. Aceeași scară.|blocul secționat, patru geamuri aprinse
b|N|S|Poate te-ai recunoscut deja în unul dintre ei.|al cincilea geam se aprinde
c|N|R|Ce știm sigur?|Dunărea, noaptea; un far de navă
c|N|R|Că războiul din Ucraina, pornit de Rusia, se aude de pe malul nostru.|pe apă tremură o lumină de pe celălalt mal
c|N|R|Pe optsprezece decembrie, lângă Sulina, dronele au lovit trei nave comerciale.|harta 3D a gurilor Dunării; trei nave, fum
c|N|R|Între douăzeci și șase și douăzeci și nouă decembrie, Tulcea și Galațiul au primit treisprezece alerte.|treisprezece bătăi de lumină pe hartă
c|N|R|Pe douăzeci și opt, serviciul rus de informații a spus unde ar cădea primele lovituri. Pe radare din Polonia și din România.|o antenă generică se rotește în ceață
c|N|R|Dacă NATO ar ataca Rusia. Acel „dacă” contează.|antena se oprește
c|N|R|Șeful Armatei Române spunea, în două mii douăzeci și cinci, că un atac direct e puțin probabil. Dar nu exclus.|o balanță care nu se așază
c|N|R|Deci nimeni nu-ți poate spune cinstit „vine”. Și nimeni nu-ți poate spune „sigur nu”.|ace de busolă care tremură
c|N|S|Rămâne o întrebare mai mică. Și mai folositoare. Ce faci în primele șase minute?|cronometrul pornește
d|N|S|Unu și cincizeci și doi. Blocul doarme.|blocul 3D, o singură lumină, la parter
d|N|S|Întâi, telefoanele. Apoi, sirena. Cincisprezece sunete scurte. Așa sună alarma aeriană.|sirena de pe acoperiș; porumbeii își iau zborul
d|N|S|Irina are de ales. Patru etaje pe scări, cu un om de șaptezeci și opt de ani. Sau holul.|două căi luminate în blocul secționat
d|N|S|Sfatul oficial e simplu. Adăpost, dacă ajungi. Dacă nu, înăuntru. Departe de geamuri și de zidurile dinspre stradă.|geamul se stinge, holul se aprinde
d|N|S|Radu e la balcon. Filmează.|silueta lui, telefonul ridicat
d|N|S|Dumitru caută borcanul.|șuruburile se varsă pe gresie
d|D|S|Unde l-am pus, frate?|mâini printre șuruburi
d|N|S|Trei minute.|cronometrul
d|N|S|Scara se umple. Papuci. Pături. O pisică într-un rucsac.|picioare pe trepte, pisica scoate capul
d|N|S|Cinci.|lanterne care se leagănă
d|N|S|Cheia intră în lacăt. Și nu se învârte.|mâna forțează; rugina se scutură
e|N|S|A doua oară, se învârte.|ușa grea scârțâie
e|N|S|Înăuntru: biciclete. Borcane. O canapea. Un brad de plastic.|lanterna trece de la un obiect la altul
e|N|R|România are șase mii cinci sute cincizeci și opt de adăposturi. Pe hârtie.|uși mici, multe, pe o planșă fără adrese
e|N|R|În noiembrie, erau complet funcționale o mie patruzeci și două.|ușile se închid pe rând
e|N|R|Un subsol ocupat trebuie golit în douăzeci și patru de ore.|un ceas mare
e|N|S|Ei au avut șase minute.|un ceas mic, lângă
e|N|R|La Kiev, în prima dimineață, oamenii au coborât la metrou. Cu pături, cu medicamente, cu animalele în brațe.|ARHIVĂ; apoi scări rulante, siluete
e|N|R|Mulți nu crezuseră nici ei că vine.|o mână ține o zgardă
e|N|S|Sus se aude o bubuitură. Departe.|praful cade din tavan
e|N|S|Nu mai spune nimeni nimic. Dumitru mută canapeaua.|toți pun mâna; canapeaua alunecă
f|N|S|Dimineață. Blocul e întreg. Orașul e întreg.|soarele pe fațadă, un geam se deschide
f|N|S|Dar jumătate de cartier e la coadă. La bancomat. La benzină. La farmacie.|coada înaintează cu un pas
f|N|S|Radu pune mâna pe ultimele baxuri de apă. În spatele lui, o femeie cu un copil se uită la raftul gol.|raftul gol, o etichetă se leagănă
f|N|S|Nu lipsa a golit raftul. Graba.|căruciorul se oprește
f|N|R|Așa a fost și la Kiev, din prima zi.|ARHIVĂ: cozi, 24 februarie 2022
f|N|R|Dar ceva n-a căzut. Cardurile. Banca centrală avea un plan făcut dinainte, iar plățile au mers.|un card, o lumină verde
f|N|R|Asta înseamnă pregătire. Nici n-o observi. Doar că merge cardul.|bonul iese din aparat
f|N|S|Radu se întoarce. Îi pune femeii un bax în brațe. Fără o vorbă.|două perechi de mâini
g|N|S|La București se hotărăște.|o masă lungă, scaune, siluete fără chip
g|N|R|Președintele poate institui starea de asediu. Prin decret, semnat și de premier. Apoi, în cel mult cinci zile, cere votul Parlamentului.|penița, o foaie fără text lizibil, o ușă dublă
g|N|R|La Kiev, din prima seară, între zece noaptea și șapte dimineața n-ai mai avut voie pe stradă.|semafoare care clipesc în gol
g|N|R|Apoi, NATO. Articolul cinci. Toată lumea a auzit de el. Puțini l-au citit.|o foaie se întoarce
g|N|R|Spune că un atac asupra unuia e un atac asupra tuturor. Adevărat.|steaguri pe aceeași sfoară
g|N|R|Dar mai spune că fiecare ajută așa cum crede că e nevoie.|steagurile se mișcă diferit în vânt
g|N|R|Poate trimite mult. Poate trimite puțin.|o balanță; o greutate mare, una mică
g|N|R|A fost folosit o singură dată. După unsprezece septembrie. Pentru America.|două coloane de lumină, noaptea
g|N|R|La noi erau deja, în două mii douăzeci și cinci, vreo mie cinci sute de militari aliați. Și s-a exersat cum ajung la cinci mii.|un tren cu prelate trece printr-o gară de munte
g|N|S|Dar până vin, trec zile. Iar primele zile sunt ale noastre.|șinele goale, soarele apune
h|N|S|A doua zi, cineva bate la Radu.|umbra de sub ușă
h|R|S|Nu e războiul meu.|lanțul de la ușă
h|N|R|Dar legea nu întreabă al cui e. La mobilizare, la război sau în stare de asediu, armata redevine obligatorie.|bocanci noi, șiruri, pe un raft
h|N|R|Pentru bărbații apți, între douăzeci și treizeci și cinci de ani. Și pot fi chemați rezerviștii.|o rolă de sârmă, un gard, siluete la rând
h|N|R|Are și scutiri. De pildă, pentru cel care e singurul sprijin al unei familii în nevoie.|o masă cu o singură farfurie în plus
h|N|R|Și are loc pentru cine nu poate, din credință sau din conștiință, să ridice arma. Slujește altfel.|o targă, două perechi de mâini
h|N|R|Mașina lui poate fi luată. Temporar. Cu acte și cu despăgubire.|cheia mașinii pe o tejghea
h|N|S|Radu are treizeci și patru de ani.|un buletin fără date, întors
h|N|S|Se așază pe trepte, lângă Dumitru.|două spinări, pe scară
h|D|S|Ți-e frică?|mâna lui rupe un covrig
h|R|S|Tu ce crezi?|firimituri
h|N|S|Dumitru îi dă jumătate de covrig.|covrigul trece dintr-o mână în alta
i|N|S|A doua noapte. Curentul cade.|blocul se stinge etaj cu etaj
i|N|S|Pe telefoane apare un filmuleț. Patruzeci de secunde. Coloane de mașini, pe un pod.|un ecran neclar, reflectat într-un geam
i|V|S|Au trecut podul!|o ușă izbită
i|N|S|Îl trimite unul care se temea de război. Și unul care râdea de el.|două degete apasă deodată
i|N|S|În câteva minute, toată scara fuge. Genți. Copii. Cineva cade.|blocul secționat, puhoi pe trepte
i|N|S|Irina strigă. N-o aude nimeni.|o lanternă lovită de podea
i|D|S|Stați! Cine a filmat asta?|umbra lui umple ușa
i|N|S|Dumitru nu crede nimic pe cuvânt. Așa că nu crede nici asta.|tăcere; toți se întorc
i|D|S|Ce scrie pe indicatorul ăla?|degetele măresc imaginea
i|N|S|Nu scria în română. Filmulețul era vechi. Din altă țară.|ecranul se stinge în mâna cuiva
i|N|R|Se întâmplă pe bune. În primele paisprezece ore ale războiului din Ucraina, verificatorii găsiseră deja treizeci și patru de informații false.|ecrane care se aprind ca niște chibrituri
i|N|S|În noaptea aceea, peste bloc n-a căzut nimic. Și totuși, era să moară oameni.|un pantof de copil pe trepte; o mână îl ridică
i|N|S|I-a oprit omul care nu crede orice.|Dumitru, singur pe scară, răsuflă
j|N|S|A treia dimineață. Irina se întoarce din gardă.|pași obosiți, zorii pe scară
j|N|S|Radu cară apă la etajele de sus. Dumitru a golit subsolul.|bidoane, bicicletele la soare
j|N|S|Tatăl ei s-a rugat două nopți la rând. Și a ținut lanterna.|mâini bătrâne, împreunate pe o lanternă
j|N|S|Nimeni n-a întrebat pe nimeni cu cine votează.|patru farfurii pe o masă în scară
j|N|S|Au trecut șaptezeci și două de ore.|cronometrul se oprește
j|N|R|Exact pentru atât îți spun și autoritățile să te poți descurca singur. Trei zile.|trei sticle de apă, soarele trece prin ele
k|N|S|Acum, dă timpul înapoi.|totul curge invers prin blocul secționat
k|N|S|Unu și cincizeci și doi. Același bloc. Aceleași telefoane.|geamurile se aprind iar, unul câte unul
k|N|S|Dar, cu o săptămână înainte, au pus câteva lucruri la locul lor.|o listă scrisă de mână pe avizier
k|N|S|Apă. Patru litri de om, pe zi.|bidoane umplute la chiuvetă
k|N|S|Un rucsac la ușă. Lanternă, medicamente, acte.|fermoarul se închide
k|N|S|Un loc de întâlnire, dacă nu mai merg telefoanele.|un copac din fața blocului
k|N|S|Și o cheie, într-un cui, la intrare. Cu etichetă.|cheia se leagănă și se liniștește
k|N|S|Scara coboară. Fără să alerge. Jos e lumină.|ușa deschisă, lumină caldă
k|I|S|Deci acum crezi?|umbrele lor pe zid
k|D|S|Nu.|pauză
k|D|S|Dar cheia las-o acolo.|el se uită spre cui
k|N|S|Poate nu va suna niciodată. La asta sperăm toți.|zorii peste bloc
k|N|S|Și atunci rămâi cu un subsol curat, cu niște apă și cu un vecin pe care îl știi pe nume.|un copil își ia bicicleta din subsolul gol
k|N|R|Galațiul a avut șase minute.|ceasul de la început
k|N|S|Întreabă mâine. La tine în bloc, cine are cheia?|cheia, în cui
"""
def rows():
    n={}
    for r in S.strip().split("\n"):
        c,v,k,t,m=r.split("|"); n[c]=n.get(c,0)+1; yield dict(id=f"{c}{n[c]:02d}",cap=C[c],cine=v,tip=k,text=t,misca=m)
if __name__=="__main__":
    L=list(rows()); r=pathlib.Path(__file__).parents[1]
    (r/"voice/lines.json").write_text(json.dumps(L,ensure_ascii=False,indent=1))
    o=["# Scenariul (generat din `scripts/scenariu.py`; nu se editează aici)"]; p=None
    for l in L:
        if l["cap"]!=p: p=l["cap"]; o.append(f"\n## {p}")
        o.append(f"- {'' if l['cine']=='N' else '**'+l['cine']+':** '}{l['text']} `{l['tip']}`\n  _{l['misca']}_")
    (r/"plans/scenariu.md").write_text("\n".join(o)+"\n")
    w=sum(len(re.findall(r"\w+",l["text"])) for l in L); print(len(L),"replici,",w,"cuvinte,",sum(len(l["text"]) for l in L),"caractere; ~%.1f min"%(w/150+len(L)*.55/60))
