# head()  starting ki 5 rows dikhata hai 
#tail ()   last ki 5 rows dikhata hai 



import pandas as pd 

df = pd.read_excel("C:\\Users\\axay1\\Downloads\\SampleSuperstore.xlsx") 
print(df)
print("satrting 5 rows")
print(df.head())


print("last ki 5 rows")
print(df.tail)

print ("info your data set ")
print(df.info())


print("describe your data set ")
print(df.describe())

print(df.isnull())