import csv

file_path = 'test_location_info.csv'

with open(file_path, newline='', encoding='utf-8') as csvfile:
    csv_reader = csv.reader(csvfile, delimiter=',')
    
    # Optional: Skip the header row if present
    # next(csv_reader, None)
    
    # Store all data in a list
    data = [row for row in csv_reader]
    
    continent_list = []
    country_list = []

    # Print the data
    for row in data:
        continent_list.append(row[2])
        country_list.append(row[3])


print('########################################################')

print(file_path)

print('########################################################')

continent_dict = {}
for continent in set(continent_list):
    value = continent_list.count(continent)
    continent_dict[str(continent)] = value

print("All individual continents included and their counts: ")
print(continent_dict)

print('########################################################')

country_dict = {}
for country in set(country_list):
    value = country_list.count(country)
    country_dict[str(country)] = value

print("All individual countries included and their counts: ")
print(country_dict)

print('########################################################')