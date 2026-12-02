Am ales un dataset cu zboruri si preturi de pe kaggle.
Fisierul initial era prea mare si din acest motiv am facut un script in python prin care am pastrat 5000 de randuri si doar coloanele de care aveam nevoie.
Proprietatile pe care le-am inregistrat in baza de date sunt urmatoarele: ,,Source" de tip string, ,,Airline" de tip string, ,,Destination" de tip string si ,,Price" de tip double.
Pentru lab 3, cele 5000 de item-uri au fost incarcate in catalogul recombee prin api cu ajutorul cererilor de tip batch.
Pentru lab 6, am trimis prin cereri de tip batch 155 de interactiuni de tip AddDetailView pentru 21 de utilizatori (user_001 - user_020 si un utilizator demonstrativ, demo_user). Dupa ce demo_user a vizualizat 5 zboruri spre Cochin, am rulat RecommendItemsToUser si am obtinut 5 recomandari relevante pe ruta Delhi -> Cochin (Air India): flight_971 (7934.0), flight_970 (11552.0), flight_967 (10493.0), flight_927 (5022.0) si flight_911 (11972.0).
