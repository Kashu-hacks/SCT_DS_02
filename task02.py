import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_excel("titanic_sample.xlsx")

print(data.head())

plt.bar(["Survived", "Not Survived"], data["Survived"].value_counts())
plt.title("Survival Distribution")
plt.show()

data["Sex"].value_counts().plot(kind="bar", color=["blue", "pink"])
plt.title("Gender Distribution")
plt.show()

data["Pclass"].value_counts().sort_index().plot(kind="bar", color="skyblue")
plt.title("Passenger Class Distribution")
plt.show()

data["Age"].hist(bins=10, color="green")
plt.title("Age Distribution")
plt.show()

data.boxplot(column="Fare", by="Pclass")
plt.title("Fare vs Class")
plt.suptitle("")
plt.show()
