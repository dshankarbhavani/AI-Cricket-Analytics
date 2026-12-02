import pandas as pd
from sklearn.model_selection import train_test_split
from notebooks.create_dataset import players
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score
import joblib

df=pd.DataFrame(players)

#handling missing values
df=df.fillna(0)


X=df[["wickets","balls","overs"]]
y=df["runs"]
print("Missing values")
print(X.isnull().sum())


print("Features")
print(X)

print("Target")
print(y)

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

print("Training data:",len(X_train))
print("Testing data:",len(X_test))

model=LinearRegression()
model.fit(X_train,y_train)
print("model tain completed")


predictions=model.predict(X_test)
print("Actual runs")
print(y_test)

print("Predicted runs")
print(predictions)


mae=mean_absolute_error(y_test,predictions)
print("Mean absolutly error",mae)


r2=r2_score(y_test,predictions)
print("R2 score",r2)

joblib.dump(model,"cricket_model.pkl")
print("Model saved successfully!")
