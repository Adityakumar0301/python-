class Factory:
    def __init__(self,material,zip,pocket):
        self.material = material
        self.zip = zip
        self.pocket = pocket


reebok = Factory("leather",3,2)
campus = Factory("nylon",4,3)

print(reebok.pocket)
print(reebok.zip)
print(campus.pocket)
print(campus.zip)