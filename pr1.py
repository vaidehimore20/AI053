import pandas as pd
data=pd.read_csv(r"C:\Users\JEMSBOND\Desktop\pythonAI\marks.csv")
print (data['Eligibility'].unique())
data['Eligibility']=data['Eligibility'].map({'Yes':1,'No':2})
x=data.drop('Eligiblity',axis=1)
y=data['Eligibility']