from .mapping import mapping
from elasticsearch import Elasticsearch
from dataLoader.Loader import Loader





class Alastic:
    def __init__(self):
        self.db=Loader()
        self.data=self.db.get_data()
        self.es = Elasticsearch('http://localhost:9200')
        self.es.indices.delete(index='my_index', ignore_unavailable=True)
        self.es.indices.create(index='my_index', body={"mappings": mapping})
    
    
    def Loading_Data_Alastic(self):
            for doc in self.data:
                document = {
                    'TweetID': float(doc['TweetID']),
                    'CreateDate': doc['CreateDate'],
                    'Antisemitic': int(doc['Antisemitic']),
                    'text': doc['text'],
                    "weapons": None,   
                    "emotion": None,}
                self.es.index(index='my_index', body=document)

    def GetData(self):
        self.res = self.es.search(
        index='my_index',
        body={
        "query": {"match_all": {}},
        "size": 1000
            },
        )
        self.docs = [hit["_source"] for hit in self.res["hits"]["hits"]]
        return self.docs
    





