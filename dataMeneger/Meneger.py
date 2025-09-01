from dataAlastic.Alastic import Alastic
from dataProcessing.dataProcessing import dataProcessing
from dataweapons.dataweapons import dataweapons







class Meneger:
    def __init__(self):
        self.b=dataProcessing()
        self.b.pushData()

        self.c=dataweapons()
        self.c.insert_weapons()
        self.c.delete_non_relevant()


if __name__=="__main__":
    Meneger()