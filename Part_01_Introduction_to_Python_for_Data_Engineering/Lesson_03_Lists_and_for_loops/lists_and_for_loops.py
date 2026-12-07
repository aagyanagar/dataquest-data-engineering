row_2 = ['Instagram',0.0,'USD',2161558,4.5]
row_3 = ['Clash of Clans',0.0,'USD',2130805,4.5]

row_1 = ['Facebook', 0.0, 'USD', 2974676, 3.5]
row_2 = ['Instagram', 0.0, 'USD', 2161558, 4.5]
row_3 = ['Clash of Clans', 0.0, 'USD', 2130805, 4.5]
ratings_1 = row_1[3]
ratings_2 = row_2[3]
ratings_3 = row_3[3]
total = row_1[3] + row_2[3] + row_3[3]
average = total/3

row_1 = ['Facebook', 0.0, 'USD', 2974676, 3.5]
row_2 = ['Instagram', 0.0, 'USD', 2161558, 4.5]
row_3 = ['Clash of Clans', 0.0, 'USD', 2130805, 4.5]
ratings_1 = row_1[-1]
ratings_2 = row_2[-1]
ratings_3 = row_3[-1]
total = row_1[-1] + row_2[-1] + row_3[-1]
average = total/3

row_1 = ['Facebook', 0.0, 'USD', 2974676, 3.5]
row_2 = ['Instagram', 0.0, 'USD', 2161558, 4.5]
row_3 = ['Clash of Clans', 0.0, 'USD', 2130805, 4.5]
row_4 = ['Temple Run', 0.0, 'USD', 1724546, 4.5]
row_5 = ['Pandora - Music & Radio', 0.0, 'USD', 1126879, 4.0]
fb_rating_data = [row_1[0],row_1[3],row_1[-1]]
insta_rating_data = [row_2[0],row_2[3],row_2[-1]]
pandora_rating_data = [row_5[0],row_5[3],row_5[-1]]
avg_rating = (row_1[-1] + row_2[-1] + row_5[-1])/3

row_1 = ['Facebook', 0.0, 'USD', 2974676, 3.5]
row_2 = ['Instagram', 0.0, 'USD', 2161558, 4.5]
row_3 = ['Clash of Clans', 0.0, 'USD', 2130805, 4.5]
row_4 = ['Temple Run', 0.0, 'USD', 1724546, 4.5]
row_5 = ['Pandora - Music & Radio', 0.0, 'USD', 1126879, 4.0]
first_4_fb = row_1[:5]
last_3_fb = row_1[-3:]
pandora_3_4 = row_5[2:4]
print(first_4_fb)
print(last_3_fb)
print(pandora_3_4)

row_1 = ['Facebook', 0.0, 'USD', 2974676, 3.5]
row_2 = ['Instagram', 0.0, 'USD', 2161558, 4.5]
row_3 = ['Clash of Clans', 0.0, 'USD', 2130805, 4.5]
row_4 = ['Temple Run', 0.0, 'USD', 1724546, 4.5]
row_5 = ['Pandora - Music & Radio', 0.0, 'USD', 1126879, 4.0]
app_data_set = [row_1,row_2,row_3,row_4,row_5]
avg_rating = (row_1[-1] + row_2[-1] + row_3[-1] + row_4[-1] + row_5[-1] )/ 5

opened_file = open("AppleStore.csv", encoding="utf-8")
read_file = opened_file.read()
print(read_file[:300])
opened_file.close()

opened_file = open("AppleStore.csv", encoding="utf-8")
read_file = opened_file.read()
new_line_split = read_file.split("\n")
opened_file.close()
header = new_line_split[0].split(",")
data_row_1 = new_line_split[1].split(",")
data_row_2 = new_line_split[2].split(",")
first_three_lists = [header,data_row_1,data_row_2]
print(first_three_lists[0])
print(first_three_lists[1])
print(first_three_lists[2])

header = new_line_split[0]
data_row_1 = new_line_split[1]
data_row_2 = new_line_split[2]
first_three = [header,data_row_1,data_row_2]
index = 0
for row in first_three:
    first_three = row.split(",")
    print(first_three[index])
    index += 1

print(first_three)

opened_file = open("AppleStore.csv", encoding="utf-8")
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
opened_file.close()
print(len(apps_data))
print(apps_data[:1])
print(apps_data[:2])

opened_file = open("AppleStore.csv", encoding="utf-8")
rating_sum = 0
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
for row in apps_data[1:] :
    rating = float(row[7])
    rating_sum = rating_sum + rating

print(rating_sum)
avg_rating = rating_sum/7196
print(avg_rating)

opened_file = open("AppleStore.csv", encoding="utf-8")
from csv import reader
read_file = reader(opened_file)
apps_data = list(read_file)
all_ratings = []
for row in apps_data[1:] :
    rating = float(row[7])
    all_ratings.append(rating)

avg_rating = sum(all_ratings)/len(all_ratings)
print(avg_rating)