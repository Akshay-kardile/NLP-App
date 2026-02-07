# Import
import paralleldots

class API:
    def __init__(self):
        paralleldots.set_api_key('IH40CCC3pwUFU6jRcoyzug4ShpopFEtpLFigQEZImmk')
    
    def sentiment_analysis(self,text):
        sentiment = paralleldots.sentiment('Come on, lets play together')
        return sentiment

    def ner(self, text):
        name_recognation=paralleldots.ner(text)

    def emotion_prediction (self, text):
        emotions=paralleldots.emotion(text)
