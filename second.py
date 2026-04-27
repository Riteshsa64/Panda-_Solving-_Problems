import pandas as pd

data = {
    'Name': ['Amit', 'Riya', 'Karan', 'Sneha', 'Raj'],
    'Workout_Hours': [1, 2, 1.5, 2.5, 1],
    'Calories_Burned': [200, 350, 250, 400, 180],
    'Sessions': [2, 4, 3, 5, 2]
}

df = pd.DataFrame(data)
print(df)
ans1=df['Calories_Burned'].mean() 
print(ans1)

ans2=df['Calories_Burned'].idxmax() 
print(ans2)
ans3=df['Calories_Burned'].idxmin()
print(ans3)
ans4=df['Workout_Hours'].max()
print(ans4)
ans5=df['Calories_Hours']=df['Calories_Burned']/df['Workout_Hours']
print(ans5)
