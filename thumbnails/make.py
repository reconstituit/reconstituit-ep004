import sys; sys.path.insert(0,"../reconstituit-core/montaj")
from miniatura import *
R=sys.argv[1]+"/"; O="thumbnails/ep004_"
go(O+"1_sase.jpg",shade(low(base(R+"i05_fuga.jpg",.5,.2,.94,.62,1.25),330,.55),640,120,900,300,.35),[("AI 6 MINUTE",640,690,225,I,"c")])
go(O+"2_cheia.jpg",low(base(R+"a_lacat.jpg",.5,.4,.8,.62,1.25),300,.6),[("CINE ARE",40,480,170,I,"l"),("CHEIA?",40,690,215,RD,"l")])
go(O+"3_daca.jpg",low(base(R+"i06_irina.jpg",.42,0,.78,.58,1.25),330,.6),[("ȘI DACĂ",30,655,195,I,"l"),("VINE?",1250,655,195,RD,"r")])
go(O+"4_usa.jpg",low(base(R+"d09_scara2.jpg",.5,.25,.92,.58,1.25),330,.6),[("6 MINUTE",40,690,235,RD,"l")])
