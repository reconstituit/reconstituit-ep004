import sys; sys.path.insert(0,"../reconstituit-core/montaj")
from miniatura import *
R=sys.argv[1]+"/"; O="thumbnails/ep004_"
go(O+"1_sase.jpg",shade(low(base(R+"i05_fuga.jpg",.5,.2,.94,.62,1.25),330,.55),640,120,900,300,.35),[("AI 6 MINUTE",640,690,225,I,"c")])
go(O+"2_cheia.jpg",low(base(R+"a_lacat.jpg",.5,.4,.8,.62,1.25),300,.6),[("CINE ARE",40,480,170,I,"l"),("CHEIA?",40,690,215,RD,"l")])
go(O+"3_daca.jpg",low(base(R+"i06_irina.jpg",.42,0,.78,.58,1.25),330,.6),[("ȘI DACĂ",30,655,195,I,"l"),("VINE?",1250,655,195,RD,"r")])
go(O+"4_usa.jpg",low(base(R+"d09_scara2.jpg",.5,.25,.92,.58,1.25),330,.6),[("6 MINUTE",40,690,235,RD,"l")])
# a doua rundă (30 dec): o singură față, mare; imagini Z-Image `zimg_t4`
if len(sys.argv)>2:
    Z=sys.argv[2]+"/"
    go(O+"5_fata.jpg",shade(base(Z+"t4_fata_a.jpg",1,0,1,.62,1.3),330,380,560,520,.45),[("AI",45,210,188,I,"l"),("6",245,210,188,RD,"l"),("MINUTE",45,412,188,I,"l")])
    go(O+"6_geam.jpg",base(Z+"t4_geam_a.jpg",.35,.0,.94,.55,1.3),[("ȘI",50,395,200,I,"l"),("ACUM?",50,660,215,RD,"l")])
    go(O+"7_cheie.jpg",low(base(Z+"t4_cheie_b.jpg",.3,.2,.94,.6,1.3),400,.45),[("O SINGURĂ",40,520,140,I,"l"),("CHEIE",40,695,185,RD,"l")])
