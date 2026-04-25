import pandas as pd
 
url =  "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
 
df = pd.read_csv(url)
 
print (df.head())
 
print(df.columns)
 
print(df.shape)
  
media = (df["Age"].mean())
print(media)
 
mulheres = ((df["Sex"] == "female").sum())
print (mulheres)
 
 
maiores_30 = ((df["Age"] > 30).sum())
print(maiores_30)
 
def processar (df, funcao):
    return funcao (df)
 

def calcular(df):
    return (df["Survived"] == 1).sum()


resultado = processar(df, calcular)
print(resultado)
 