#==========PROJECT GOAL==========
#to read a json file and make meanigful insights using data or data analysis using simple python

import json
 
# STEP:1 = ANALYSE DATA

def load_data(filename):
    with open("data.json") as f:
        data = json.load(f)
    return data

data = load_data("data.json")
print(data) 

#write a function to display user and their connection

def load_user(data):
    print("users and their connections\n")
    for user in data["users"]:
        print(f"{user["name"]} is friends with: {user['friends']} and liked pages  are{user["liked_pages"]}")
        print()
    for  pages in data["pages"]:
        print(f"{pages["id"] }: {pages["name"]} ")
load_user(data)

#STEP: 2 CLEANING AND STRUCTURING DATA

#**Problems:**
#1. User **ID 3** has an empty name.
#2. User **ID 4** has a duplicate friend entry.
#3. User **ID 5** has no connections or liked pages (inactive user).
#4. The **pages list** contains duplicate page IDs.

def clean_data(daat2):
    #remove user with empty name
    data2["users"] = [user for user in data["users"] if user["name"].strip()]
    #remove user with duplicate friends
    for user in data2["users"]:
        user["friends"] = list(set(user["friends"]))
    #remove inactive user
    data2["users"] = [user for user in data["users"] if user["friends"] or user["liked_pages"]]
    #remove duplicate pages
    unique_pages={}
    for page in data2["pages"]:
        unique_pages[page["id"]]= page
    data2["pages"] = list(unique_pages.values())
    
    return data2


data2=load_data("dat2.json")
data2 = clean_data(data2)
json.dump(data, open("cleaned_data2.json", "w"),  indent=4)
print("data_2 cleaned succesfully")

#STEP: 3 ADDING FUNCTION PEOPLE YOU MAY KNOW


def people_you_may_know(user_id, data):
    user_friends ={}
    for user in data["users"]:
        user_friends[user["id"]]=set(user["friends"])
    if user_id not in user_friends:
        return []
    direct_friends = user_friends[user_id]
    suggestions ={}
    for friend in direct_friends:
        for mutual in user_friends.get(friend, []):
            if mutual != user_id and mutual not in direct_friends:
                suggestions[mutual] = suggestions.get(mutual, 0) + 1
    sorted_suggestions = sorted(suggestions.items(),key=lambda x:x[1], reverse= True)
    return [user_id for user_id, _ in sorted_suggestions]


    



#load the data
print(data)
user_id = 1
recc = people_you_may_know(user_id, data)
print(recc)
    
