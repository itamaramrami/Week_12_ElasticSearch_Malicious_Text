import csv

class Loader:
    def __init__(self):
        self.data_list = []
        with open(r"C:\Users\IMOE001\Desktop\elasticsearch\data\tweets_injected 3.csv", 'r' , encoding='utf-8', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                self.data_list.append(row)

    def get_data(self):
        return self.data_list

