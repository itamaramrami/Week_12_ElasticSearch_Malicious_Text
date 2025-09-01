mapping = {
    'properties': {
        'TweetID':{'type': 'float'},
        'CreateDate': {'type': 'text'},
        'Antisemitic': {'type': 'long'},
        'text': {
            'type': 'text',
            'fields': {
                'keyword': {
                    'type': 'keyword',
                    'ignore_above': 256
                }
            }
        },
        'weapons':{'type': 'keyword'},
        'emotion':{'type': 'text'}
        
        
    }
}