import pandas as pd 

data = {
    "name":['a','b','c','d','f','e'],
    "age":[10,20,30,40,50,60],
"salary":[10000,20000,40000,60000,79999,90000],
"performance score":[55,60,70,80,90,100]
}

df=pd.DataFrame(data)
print(df)

# print(df.info())
# print(df.describe())

# print(df.shape)
# print(df.columns)

# #name = df["name"]
# #print(name)

# name = df[["name","salary","age"]]
# print(name) 

# higher_salary= df[df['salary'] > 40000]
# print(higher_salary)

# filter= df[(df['age']> 40000) & (df['salary']> 40000)]
# print(filter)

# condition = df[(df['age']> 40000) | (df['salary']> 40000)]
# print(condition)


#insert new columns in data set 


df.insert(0, "Employee id",[10,20,30,40,50,60])
print(df)


# upgrade the value expasific columne value 

# df.loc[0, "performance score"]=70
# print(df)

# increasing salary by 5% "" not complte"


# df["salary"]= df["salary"] = * 2 
# print(df)


# df.drop(columns=["performance score","Employee id"], inplace=True)

# print(df)


# handling missing data set 
# df.dropna(inplace=True)
# print(df)


# missing value fill krne k liye 
# df["salary"].fillna (df["salary"].mean(), inplace=True)
# print(df)


# time series data k sath kaam karo to uski value fill krne k liye 
# df['value']=df['value'].interpolate (method='linear')
# print(df)


# assending and decinding orderd

# df.sort_values = (by=['name','age',], assending = ['true','false'], inpalce=true)

# print(df)

# # two years k data ko merging krne k liye 

# df.merged =  pd.merged( data 1,data 2, on ="column name" , how= "inner")
# print(df)  


a = 1
b= 2
c = a + b
print(c)