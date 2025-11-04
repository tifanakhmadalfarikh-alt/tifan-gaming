import pandas as pd
data = pd.read_excel("Data_Wisudawan.xlsx")
data['Grade'] = ['A' if IPK >= 3.75 else 'B+' if IPK >= 3.5 else 'B' if IPK >= 3.0 else 'C' if IPK >= 2.5 else 'D' for IPK in data['IPK']]
data['Predikat'] = ['Cumlaude' if (IPK >= 3.75 and study <= 8) else 'Sangat Memuaskan' if (IPK >= 3.5 and study <= 9)else 'Memuaskan' if IPK >= 3.0 else 'Cukup' for IPK, study in zip(data['IPK'], data['Lama Studi (Semester)'])]
print(data)