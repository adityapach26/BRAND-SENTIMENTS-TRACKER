positive_words=[
    "surge", 
    "breakthrough", 
    "profit", 
    "growth", 
    "gain", 
    "success", 
    "partnership", 
    "innovation", 
    "buy", 
    "bullish", 
    "expansion", 
    "excellent", 
    "upgrade", 
    "leader", 
    "record-breaking",
    "advantage"
    ]

negative_words=[
    "crash", 
    "lawsuit", 
    "debt", 
    "loss", 
    "decline", 
    "investigation", 
    "fail", 
    "drop", 
    "sell", 
    "bearish", 
    "layoff", 
    "scandal", 
    "plunge", 
    "risk", 
    "bankruptcy"



]
import pandas as pd
def get_sentiment():
    dataset=pd.read_csv("data.csv")
    x=dataset.iloc[:,1].values
    sentiment_values=[]

    list_len=len(x)
    for i in range(0,list_len):
        text=(str(x[i]).lower())
        pos_word=0
        neg_word=0
        for y in positive_words:
            if y in text:
                pos_word+=1
        for m in negative_words:
            if m in text:
                neg_word+=1
        if pos_word>neg_word:
            sentiment_values.append(1)
        elif pos_word<neg_word:
            sentiment_values.append(-1)
        else:
            sentiment_values.append(0)
    return sentiment_values



    