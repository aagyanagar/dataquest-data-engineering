opened_file = open('AppleStore.csv', encoding='utf-8')
from csv import reader 
read_file = reader(opened_file)
apps_data = list(read_file)
opened_file.close()

free_apps_ratings = []
for row in apps_data[1:]:
    rating = float(row[8])
    price = float(row[5])
    
    if price == 0:
        free_apps_ratings.append(rating)

avg_rating_free = sum(free_apps_ratings)/len(free_apps_ratings)

a_price = 0
if a_price == 0:
    print("This is free")
if a_price == 1:
    print("This is not free")

opened_file = open('AppleStore.csv', encoding='utf-8')
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
opened_file.close()

non_free_apps_ratings = []
for row in apps_data[1:]:
    rating = float(row[8])
    price = float(row[5])   
    if price != 0.0:
        non_free_apps_ratings.append(rating)
    
avg_rating_non_free = sum(non_free_apps_ratings) / len(non_free_apps_ratings)

opened_file = open('AppleStore.csv', encoding='utf-8')
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
opened_file.close()
non_games_rating = []
for row in apps_data[1:]:
    rating = float(row[8])
    genre = row[12]
    if genre != 'Games':
        non_games_rating.append(rating)
        
avg_rating_non_games = sum(non_games_rating)/len(non_games_rating)

opened_file = open('AppleStore.csv', encoding='utf-8')
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
opened_file.close()

free_games_ratings = []
for row in apps_data[1:]:
    rating = float(row[8])
    price = float(row[5])
    genre = row[12]
    if price == 0 and genre == "Games":
        free_games_ratings.append(rating)

avg_rating_free_games = sum(free_games_ratings)/len(free_games_ratings)

opened_file = open('AppleStore.csv', encoding='utf-8')
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
opened_file.close()

games_social_ratings = []
for row in apps_data[1:]:
    rating = float(row[8])
    genre = row[12]
    if genre == "Games" or genre == "Social Networking":
        games_social_ratings.append(rating)

avg_games_social = sum(games_social_ratings)/len(games_social_ratings)

opened_file = open('AppleStore.csv', encoding='utf-8')
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
opened_file.close()

non_free_games_social_ratings = []
for row in apps_data[1:]:
    rating = float(row[8])
    genre = row[12]
    price = float(row[5])
    if (genre == "Social Networking" or genre == "Games") and price != 0:
        non_free_games_social_ratings.append(rating)

avg_non_free = sum(non_free_games_social_ratings) / len(non_free_games_social_ratings)

opened_file = open('AppleStore.csv', encoding='utf-8')
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
opened_file.close()

non_free_non_sn_games = []
for row in apps_data[1:]:
    rating = float(row[8])
    genre = row[12]
    price = float(row[5])
    if not (genre == "Social Networking" or genre == "Games") and price != 0:
        non_free_non_sn_games.append(rating)

avg_non_free_non_sn_games = sum(non_free_non_sn_games)/len(non_free_non_sn_games)

opened_file = open('AppleStore.csv', encoding='utf-8')
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
opened_file.close()
n_apps_more_9 = 0
n_apps_less_9 = 0
ratings = []
for row in apps_data[1:]:
    
    rating = float(row[8])
    price = float(row[5])
    ratings.append(rating)
    if price > 9.0:
        n_apps_more_9 = n_apps_more_9 + 1
    if price < 9.0:
        
        n_apps_less_9 = n_apps_less_9 + 1

avg_rating = sum(ratings)/len(ratings)

opened_file = open('AppleStore.csv', encoding='utf-8')
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
opened_file.close()

for app in apps_data[1:]:
    price = float(app[5])
    if price == 0:
        app.append('free')
    else:
        app.append('non-free')

apps_data[0].append('free_or_not')
print(apps_data[0])
print(apps_data[5])

opened_file = open('AppleStore.csv', encoding='utf-8')
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
opened_file.close()

for app in apps_data[1:]:
    price = float(app[5])
    if price == 0:
        app.append("free")
    elif price > 0 and price < 20:
        app.append("affordable")
    elif price >= 20 and price < 50:
        app.append("expensive")
    elif price >= 50:
        app.append("very expensive")

apps_data[0].append("price_label")
print(apps_data[:6])






