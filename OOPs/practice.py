class Factory:
    def __init__(self, material):
        self.material = material
    def show(self):
        print(f"You material is {self.material}")

class PuneFactory(Factory):
    def __init__(self, material, zips):
        super().__init__(ma)
        self.zips = zips
    def show(self):
        print(f"YOur zips are {self.zips}")

obj = PuneFactory("leather", "calvo")
obj.show()
