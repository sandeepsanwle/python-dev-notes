# 🐼 Pandas Cheat Sheet

```python
import pandas as pd
```

## Create / Load
```python
df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
df = pd.read_csv("data.csv")
df = pd.read_excel("data.xlsx")
df.to_csv("out.csv", index=False)
```

## Inspect
```python
df.head(); df.tail(); df.sample(5)
df.shape; df.columns; df.dtypes
df.info(); df.describe()
df.isnull().sum()
```

## Select
```python
df["col"]; df[["a", "b"]]
df.loc[0, "col"]              # label-based
df.iloc[0, 1]                 # position-based
df.loc[df["age"] > 30]        # boolean filter
df.query("age > 30 and city == 'NY'")
```

## Clean
```python
df.dropna(); df.fillna(0)
df.drop_duplicates()
df.rename(columns={"a": "alpha"})
df["col"] = df["col"].astype(int)
df["col"].str.strip().str.lower()
```

## Transform
```python
df["new"] = df["a"] + df["b"]
df["c"] = df["a"].apply(lambda x: x * 2)
df.sort_values("col", ascending=False)
df["cat"].map({"y": 1, "n": 0})
```

## Group & Aggregate
```python
df.groupby("city")["salary"].mean()
df.groupby("city").agg({"salary": "mean", "age": "max"})
df["city"].value_counts()
df.pivot_table(index="city", values="salary", aggfunc="mean")
```

## Merge / Concat
```python
pd.merge(df1, df2, on="id", how="inner")   # left/right/outer
pd.concat([df1, df2], axis=0)
```

## Dates
```python
df["date"] = pd.to_datetime(df["date"])
df["year"] = df["date"].dt.year
```

---

[⬅️ Back to Cheat Sheets](./README.md)
