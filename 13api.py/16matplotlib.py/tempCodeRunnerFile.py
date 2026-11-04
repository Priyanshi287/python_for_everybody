
sales = pd.read_csv("sales.csv")
print(sales)

#creating line graph
plt.plot(sales.Month,sales.Sales,marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")