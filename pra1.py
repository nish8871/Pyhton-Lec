import requests
import pandas as pd

url="https://potterapi-fedeperin.vercel.app/en/books"
result=requests.get(url)

data=result.json()
r=pd.json_normalize(data)

print(r)