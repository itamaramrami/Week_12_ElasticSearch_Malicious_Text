from elasticsearch import Elasticsearch
from dataAlastic.Alastic import Alastic







class dataweapons:
    def __init__(self):
        self.es = Elasticsearch('http://localhost:9200')
        with open(r"C:\Users\IMOE001\Desktop\elasticsearch\data\weapon_list.txt", 'r') as file:
            self.weapons = [w.strip().lower() for w in file.read().splitlines() if w.strip()]


    def insert_weapons(self):
        update_query = {
            "script": {
                "lang": "painless",
                "source": """
                    if (ctx._source.weapons_detected == null) {
                        ctx._source.weapons_detected = [];
                    }
                    for (w in params.weapons) {
                        if (ctx._source.text.toLowerCase().contains(w)) {
                            if (!ctx._source.weapons_detected.contains(w)) {
                                ctx._source.weapons_detected.add(w);
                            }
                        }
                    }
                """,
                "params": {"weapons": self.weapons}
            },
            "query": {
                "match_all": {}  
            }
        }

        self.es.update_by_query(index="my_index", body=update_query, refresh=True)



    def delete_non_relevant(self):
        delete_query = {
            "query": {
                "bool": {
                    "must": [
                        {"term": {"Antisemitic": 0}},
                        {
                            "bool": {
                                "should": [
                                    {"term": {"emotion": "Neutral  text"}},
                                    {"term": {"emotion": "Positive text"}}
                                ]
                            }
                        }
                    ],
                    "must_not": [
                        {"exists": {"field": "weapons_detected"}}
                    ]
                }
            }
        }

        self.es.delete_by_query(index="my_index", body=delete_query, refresh=True)

