import pandas as pd

nume_fisier= 'flight_dataset.csv'

df = pd.read_csv(nume_fisier)

df = df[['Source', 'Price', 'Airline', 'Destination']]

df = df.head(5000)

df.to_csv('flight_dataset_curatat.csv', index=False)