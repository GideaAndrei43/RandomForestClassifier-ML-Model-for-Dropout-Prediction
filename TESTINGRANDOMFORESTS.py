import pandas as pd
import numpy as np
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier


dataframe=pd.read_csv('./dataIN/student_dropout_dataset_v3.csv',index_col=0);

print(dataframe.describe())


#VERIFICARE DATE:
#daca avem valori cu outlieri mari logaritmam

#Gestionare val lipsa

columns=dataframe.columns.values

# for col in columns:
#   print(col)
#   print(dataframe[col].isna().sum())
  

#Avem maxim 5% val lipsa=> inlocuim cu mediana

#Daca avem skewness mare (distributie mare cu outlieri)
#inlocuim cu mediana ,altfel, inlocuim cu medie

for col in dataframe.select_dtypes(include='number'):
  if(dataframe[col].isna().sum()>0):
    if(abs(dataframe[col].skew())>1):
      dataframe[col]=dataframe[col].fillna(dataframe[col].median());
    else:
      dataframe[col]=dataframe[col].fillna(dataframe[col].mean());
  

for col in columns:
  print(col)
  print(dataframe[col].isna().sum())
  

print(dataframe['Family_Income'].skew())
#Avem skewness peste 1=> logaritmam

dataframe['Family_Income']=np.log(dataframe['Family_Income'])
print(dataframe['Family_Income'].skew())


#SPecificare datasets
y=dataframe['Dropout'];
print(y)

#Avem coloane String. deci incercam sa le includem:

dataframe["Semester"]=dataframe["Semester"].map({
  "Year1":1,
  "Year2":2,
  "Year3":3,
  "Year4":4
})

#Coloane binare:

dataframe["Internet_Access"]=dataframe["Internet_Access"].map({
  "Yes":1,
  "No":0
})
dataframe["Part_Time_Job"]=dataframe["Part_Time_Job"].map({
  "Yes":1,
  "No":0
})
dataframe["Scholarship"]=dataframe["Scholarship"].map({
  "Yes":1,
  "No":0
})
dataframe["Gender"]=dataframe["Gender"].map({
  "Male":1,
  "Female":0
})


#O sa dam drop la ultimele 3 coloane si la prima

print(dataframe.shape)
features=dataframe.columns[:15].values;
print(features)

#Incercam sa prezicem performanta unei valori absolute
#deci nu folosim MAE folosim accuracy_score!!!

from sklearn.metrics import accuracy_score

X=dataframe[features];

X_train,X_value,y_train,y_value=train_test_split(X,y,random_state=0);

model=RandomForestClassifier(random_state=1);

model.fit(X_train,y_train);

prediction=model.predict(X_value);

print(accuracy_score(y_pred=prediction,y_true=y_value))

#Folosim classifier pentru valori 0 si 1 si regressor ptr predictii continue!!

