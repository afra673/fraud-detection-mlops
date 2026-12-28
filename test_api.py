import json, urllib.request
import pandas as pd

data = pd.read_csv("data/creditcard.csv")
for label in (0, 1):
    row = data[data["Class"].astype(int) == label].iloc[0].drop("Class")
    body = json.dumps({"features": row.to_dict()}).encode()
    req = urllib.request.Request("http://127.0.0.1:8001/predict", body,
                                 {"Content-Type": "application/json"})
    print("Actual class", label, "->", urllib.request.urlopen(req).read().decode())