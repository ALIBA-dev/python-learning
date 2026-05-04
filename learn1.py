class Sotrudnik:
    def __init__(self,imya, dolzhnjst):
        self.imya = imya
        self.dolzhnjst = dolzhnjst 

    def ppp(self):
        print(f"Hello! I'm {self.imya},work in {self.dolzhnjst}")
    def zzz(self,dni):
        oplata = dni*500
        print(f"{self.imya}zarabotal{oplata} com za {dni} day")
       
s1 = Sotrudnik("aliba", "Shfea")
s2 = Sotrudnik("rysa ","kroyshik")  

s1.ppp()
s2.ppp()
s1.zzz(22)
s2.zzz(15)

        