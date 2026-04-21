import pandas as pd
import numpy as np

rows = 1000

data = {
    "Student_ID": np.arange(1, rows+1),
    "Name": [f"Student_{i}" for i in range(1, rows+1)],
    "Department": np.random.choice(["CSE", "ECE", "MECH", "CIVIL", "EEE"], rows),
    "Year": np.random.choice([1,2,3,4], rows),
    "CGPA": np.round(np.random.uniform(5.0, 9.8, rows),2),
    "Attendance_%": np.random.randint(60, 100, rows)
}

df = pd.DataFrame(data)

file_path = "../student_data_1000.csv"
df.to_csv(file_path, index=False)

file_path