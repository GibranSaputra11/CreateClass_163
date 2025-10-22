class PersegiPanjang:
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar
        
    def keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    def luas(self):
        return self.panjang * self.lebar
    
    def __str__(self):
        return f"Persegi Panjang, Panjang {self.panjang} cm, dan lebar {self.lebar} cm"
    
try:
    panjang_input = float(input("Masukkan panjang persegi panjang (cm): "))
    lebar_input = float(input("Masukkan lebar persegi panjang (cm): "))

    pp = PersegiPanjang(panjang_input, lebar_input)
    print(pp)
    print(f"Luas: {pp.luas()} cm2")
    print(f"Keliling: {pp.keliling()} cm")
except ValueError:
    print("Input tidak valid. Harap masukkan angka.")