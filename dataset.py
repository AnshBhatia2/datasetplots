import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("changedData.csv")

counts = df["Sex"].value_counts()
counts2 = df["Pclass"].value_counts()

#plt.bar(counts.index,counts.values,color = "r")
#plt.show()

#plt.bar(counts2.index,counts2.values,color = "g")
#plt.title("Passenger Class Count")
#plt.show()

plt.pie(counts,labels=counts.index)
plt.title("Passenger Gender Pie Chart")
plt.show()