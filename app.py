import pandas as pd
company_name=input("Enter the company u want to enter data about :  ")
from fetcher import get_news
from brain import get_sentiment
import matplotlib.pyplot as plt
data_frame=pd.DataFrame(get_news(company_name))
data_frame=data_frame[['title','description','publishedAt']]


data_frame.to_csv("data.csv",index=False)
data_frame["sentiment"]=get_sentiment()
data_frame.to_csv("replica.csv")
df = pd.read_csv("replica.csv")
counts = df["sentiment"].value_counts()
counts.index = counts.index.map({
    1: "Positive",
    0: "Neutral",
    -1: "Negative"
})
plt.pie(counts, labels=counts.index,autopct="%1.1f%%")
plt.show()
