import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Priya"],
    "Age": [21, 22, 20],
    "City": ["Pune", "Mumbai", "Nagpur"]
}

df = pd.DataFrame(data)

print(df)