try:
    import numpy as np
    import pandas as pd
except ImportError:
    np = None
    pd = None

if np is None:
    print("numpy is not installed")
else:
    scores = np.array([82, 95, 88, 70, 91])
    print("Array:", scores)
    print("Mean:", scores.mean())
    print("Max:", scores.max())
    print("Scores plus 5:", scores + 5)

"""
Case 1 - Easy:
np.array() turns a normal list into a numpy array.
Arrays support fast maths over every value at once.
mean() gives the average and max() gives the highest score.
Adding 5 to the array adds 5 to every element.
"""

if pd is None:
    print("pandas is not installed")
else:
    scores = pd.Series([82, 95, 88, 70], index=["Ali", "Sara", "Mia", "John"])
    print(scores)
    print("Average:", scores.mean())
    print("Sara:", scores["Sara"])

"""
Case 2 - Medium:
A Series is a labelled one-dimensional collection.
The index gives each score a readable name.
mean() calculates the average of the values.
We can look up one value by its label.
"""

if pd is None:
    print("pandas is not installed")
else:
    data = {
        "name": ["Ali", "Sara", "Mia", "John"],
        "team": ["red", "blue", "red", "blue"],
        "score": [82, 95, 88, 70]
    }
    df = pd.DataFrame(data)
    print(df)
    print("Red team average:", df[df["team"] == "red"]["score"].mean())

"""
Case 3 - Advanced:
A DataFrame is like a spreadsheet with named columns.
The dictionary keys become column names.
The condition df["team"] == "red" keeps only red rows.
We then select the score column and take its average.
"""

if pd is None:
    print("pandas is not installed")
else:
    data = {"name": ["Ali", "Sara", "Mia"], "score": [82, None, 88]}
    df = pd.DataFrame(data)
    df["score"] = df["score"].fillna(df["score"].mean())
    print(df)
    print("Missing values:", df.isna().sum().sum())

"""
Case 4 - Extra:
Real data often has missing values.
None becomes NaN inside a pandas column.
fillna() replaces missing values with the column mean.
The final check counts any missing values that are left.
"""

import tempfile
from pathlib import Path

if pd is None:
    print("pandas is not installed")
else:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "orders.csv"
        path.write_text("team,amount\nred,120\nblue,80\nred,200\nblue,50\n", encoding="utf-8")
        df = pd.read_csv(path)
        summary = df.groupby("team")["amount"].sum()
        print("Summary:")
        print(summary)
        print("Best team:", summary.idxmax())

"""
Case 5 - Industrial:
read_csv() loads a file straight into a DataFrame.
groupby() puts rows into groups by team.
sum() adds the amount inside each group.
idxmax() returns the group with the highest total.
"""
