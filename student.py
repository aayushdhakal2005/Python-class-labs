import pandas as pd
df = pd.read_csv("student.csv")
print(df.shape)
print(df[["gender","race/ethnicity","parental level of education","lunch","math score"]].head())

# num_cols = df.select_dtypes("number").columns.tolist()
# cat_cols = df.select_dtypes("str").columns.tolist()
# # print("numeric      :", num_cols[:4]),
# print("   ", num_cols)
# print("categories:", cat_cols)
print(df['math score'].mean())
print(df['math score'].median())
print(df['math score'].mode())


print(df['math score'].max())

print(df["math score"].min())





# df= pd.DataFrame({
#    "math":[2,5,6,8,4,2]
# })

# math_mean=df["math"].mean()
# print(math_mean)
