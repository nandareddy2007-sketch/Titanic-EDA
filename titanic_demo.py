import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv("C:/Users/Nanda/Downloads/train_and_test2.csv")
print(df.shape)
print(df.size)
#print(df.info())
print(df.head(3))
print(df.tail(2))
print(df.columns)
res=df.drop([ 'zero', 'zero.1',
       'zero.2', 'zero.3', 'zero.4', 'zero.5', 'zero.6', 'Parch', 'zero.7',
       'zero.8', 'zero.9', 'zero.10', 'zero.11', 'zero.12', 'zero.13',
       'zero.14', 'zero.15', 'zero.16',  'zero.17',
       'zero.18'],axis=1)
res=res.rename(columns={"sibsp":"Siblings",
                        "2urvived":"Survived"})
res["Sex"]=res["Sex"].replace({0:"MALE",1:"FEMALE"})
res["Survived"]=res["Survived"].replace({0:"NO",1:"YES"})
print(res.head())
print(res.isnull().sum())
print(res.columns)


print(res["Sex"].value_counts())
print(res["Pclass"].value_counts())
print(res["Embarked"].value_counts())
print(res["Survived"].value_counts())


res1=res.groupby("Sex")["Survived"].value_counts()
print(res1.first)
print(res1)
res2=res.groupby("Pclass")["Survived"].value_counts()
print(res2)#orprint(res.groupby(["Pclass","Survived"]).size())
older_60=res[res['Age']>60]
print(older_60.head(5))
richest_sorted =res.sort_values(by=['Fare'], ascending=False)
print(richest_sorted.head(10))
print('\n\n\n\n',res.head(10))
res.insert(6,"Num_sur",[0 if i=="NO" else 1 for i in res["Survived"]])
print(res.head(10))
ave=res.groupby("Sex")["Num_sur"].mean()*100
print(ave)
ave=res.groupby("Pclass")["Num_sur"].mean()*100
print(ave)
print(res.isnull().any())
res=res.dropna()
print(res.isnull().any())
print(res.tail(1))
res['Age']=res["Age"].astype("int")
print(res.head(5))
print(res.duplicated().any())
res=res.sort_values(by='Age').reset_index(drop=True)
print(res.head(3))





#visualizing the data

def pclass_based_bar():
      sur_vis=res.groupby("Pclass")["Num_sur"].mean()
      plt.xlabel("Passenger class")
      plt.ylabel("Survival Rate")
      plt.bar(sur_vis.index,sur_vis.values,width=0.3,)
      plt.show()

def sex_based_bar():
        sur_vis=res.groupby("Sex")['Num_sur'].mean()
        plt.xlabel("sex")
        plt.ylabel("Survival Rate")
        plt.bar(sur_vis.index,sur_vis.values,width=0.4)
        plt.show()

def hist():
       plt.xlabel("Age")
       plt.ylabel("Members Survived")
       plt.title('NO. OF PEOPLE BASED ON AGES')
       plt.hist(res["Age"],bins=10,color='blue')
       plt.show()

def scatter():
      plt.xlabel("Age")
      plt.ylabel('Fare')
      plt.scatter(res["Age"], res["Fare"], label=["Ticket Price"])
      plt.legend()
      plt.show()

def comp_scatter():
     male=res[res["Sex"]=='MALE']
     female=res[res["Sex"]=='FEMALE']

     plt.xlabel("Age")
     plt.ylabel('Price of ticket in dollors')
     plt.scatter(male['Age'],male['Fare'],color='pink',label='MALE')
     plt.scatter(female['Age'],female['Fare'],color='gray',label='FEMALE')
     plt.legend()
     plt.show()

def lineplot():
        age_survival = res.groupby("Age")["Num_sur"].mean()
        plt.plot(age_survival.index, age_survival.values, marker='o', color='blue')
        plt.xlabel("Age")
        plt.ylabel("Survival Rate")
        plt.title("Survival Rate by Age")
        plt.show()
def corr():
        corelation={
        "Age":res["Num_sur"].corr(res['Age']),
        "Pclass":res["Num_sur"].corr(res["Pclass"])
        }
        cor_series=pd.Series(corelation)
        plt.bar(cor_series.index,cor_series.values,color='black')
        plt.ylabel('correlation with the survival rate')
        plt.xlabel('features')
        plt.title('correlation of features with examples')
        plt.show()

def show_all():
    pclass_based_bar()
    sex_based_bar()
    hist()
    scatter()
    comp_scatter()
    lineplot()
    corr()


def visualization():
        while True:
                print("\n\nvisualization based on different kinds of data")
                print('1->Bar graph based on passenger classes and number of persons survied ')
                print('2->bar graph based on gender survival')
                print('3->Histogram for representing the number of people survived based on the ages ')
                print('4->scatter plot for showing the price of tickets brought by the different ages ')
                print('5->scatterplot comparision for the male and females ticket prices ')
                print('6->line plot for obtaining the survival rate by age')
                print('7->corelation bar graph for age and Pclass based on survival rate')
                print('8->show all ')
                
                while True:
                      try:
                          ch=int(input("enter your choice "))
                      except ValueError:
                          print('enter a valid one not string or special character ')   
                      else:
                            break
                match ch:
                        case 1:
                            pclass_based_bar()
                        
                        case 2:
                            sex_based_bar()
                        case 3:
                            hist()
                        case 4:
                           scatter()
                        case 5:
                            comp_scatter()
                        case 6:
                            lineplot()
                        case 7:
                           corr()
                        case 8:
                            show_all()

                repeat=input('if you want to visualize one more press  yes else press no ').strip().lower()
                if repeat=='yes':
                      continue
                else:
                      break

visualization()        

