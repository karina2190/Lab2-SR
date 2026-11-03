import pandas as pd

df = pd.read_csv('flight_dataset_curatat.csv')
df.insert(0, 'flight_id', ['flight_' + str(i) for i in range(1, len(df) + 1)])
df.to_csv('flight_dataset_final.csv', index=False)

print("Fișierul cu ID-uri a fost creat cu succes!")