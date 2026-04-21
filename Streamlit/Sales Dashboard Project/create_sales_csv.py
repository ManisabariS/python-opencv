import pandas as pd

data = [
    ["East","Technology",200,50],
    ["East","Furniture",150,30],
    ["West","Technology",300,80],
    ["West","Office Supplies",100,20],
    ["South","Furniture",250,60],
    ["South","Technology",400,100],
    ["North","Office Supplies",180,40],
    ["North","Technology",220,55],
    ["West","Furniture",270,65],
    ["South","Office Supplies",130,25]
]

df = pd.DataFrame(data, columns=["Region","Category","Sales","Profit"])

file_path = "sales.csv"
df.to_csv(file_path, index=False)

file_path