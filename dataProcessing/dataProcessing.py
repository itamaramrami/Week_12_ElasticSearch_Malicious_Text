from dataAlastic.Alastic import Alastic
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from elasticsearch import Elasticsearch
from .mapping import mapping







class dataProcessing:
    def __init__(self,):
        self.es = Elasticsearch('http://localhost:9200')
        self.db=Alastic()
        self.db.Loading_Data_Alastic()
        self.data=self.db.GetData()
    
    def Emotion_test(self,text):
        self.score=SentimentIntensityAnalyzer().polarity_scores(text)
        if self.score["compound"]>0.5 and self.score["compound"]<1:
            return "Positive text"
        if self.score["compound"]>0 and self.score["compound"]<0.5:
            return "Neutral  text"
        if self.score["compound"]>-1 and self.score["compound"]<-0.5:
            return "Negative  text"
        else:
            return "no emotion"

    
    

    
    def Insertion_of_emotion(self):
        for doc in self.data:
            doc["emotion"]=self.Emotion_test(doc["text"])
        return self.data
    

    
    
    
    def pushData(self):
        self.data=self.Insertion_of_emotion()
        self.es.indices.delete(index='my_index', ignore_unavailable=True)
        self.es.indices.create(index='my_index', body={"mappings": mapping})
        for doc in self.data:
            self.es.index(index='my_index', body=doc)
        return self.data


    
    
    

