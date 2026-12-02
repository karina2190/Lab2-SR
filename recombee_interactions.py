import random
import pandas as pd
from recombee_api_client.api_client import RecombeeClient, Region
from recombee_api_client.api_requests import AddDetailView, Batch, RecommendItemsToUser

DATABASE_ID = "facultatea-politehnica-dev"
PRIVATE_TOKEN = "J1WK3fW8XiXGUBoeO2QPHUMPlLzdAC5ZWaQf7dU8eyurCeZv3LxX1cdM4zMoexVr"

client = RecombeeClient(DATABASE_ID, PRIVATE_TOKEN, region=Region.EU_WEST)

df = pd.read_csv("flight_dataset_final.csv")
item_ids = df["flight_id"].dropna().astype(str).tolist()

users = [f"user_{i:03d}" for i in range(1, 21)]
requests = []

for _ in range(150):
    u_id = random.choice(users)
    i_id = random.choice(item_ids)
    requests.append(AddDetailView(u_id, i_id, cascade_create=True))

demo_user = "demo_user"
demo_flights = df[df["Destination"] == "Cochin"]["flight_id"].head(5).astype(str).tolist()

if not demo_flights:
    demo_flights = item_ids[:5]

print(f"Utilizatorul '{demo_user}' a vizualizat zborurile: {demo_flights}")
for f_id in demo_flights:
    requests.append(AddDetailView(demo_user, f_id, cascade_create=True))

print(f"Trimit {len(requests)} interactiuni catre Recombee...")
batch_size = 100
for i in range(0, len(requests), batch_size):
    chunk = requests[i : i + batch_size]
    client.send(Batch(chunk))

print("Interactiunile au fost trimise cu succes!\n")

print(f"--- Recomandari pentru {demo_user} ---")
recommendations = client.send(
    RecommendItemsToUser(demo_user, 5, return_properties=True)
)

for idx, rec in enumerate(recommendations["recomms"], start=1):
    props = rec.get("values", {})
    print(
        f"{idx}. ID: {rec['id']} | "
        f"Airline: {props.get('Airline')} | "
        f"From: {props.get('Source')} -> To: {props.get('Destination')} | "
        f"Price: {props.get('Price')}"
    )