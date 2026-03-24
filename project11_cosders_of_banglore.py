raw_data = """
tech_guru,1200,250000,500,Digital_Creator,
open_research_lab,350,1250000,120,Research,
daily_fitness,5400,980000,2100,Fitness,
global_news,21000,5000000,300,Media,
helping_hands,870,430000,1800,Non-Profit,
student_life,120,12000,3500,Student,
"""

def parse_users(raw_text):
    users = []
    lines = raw_text.strip().split("\n")

    for line in lines:
        parts = line.split(",")

        user = {
            "username": parts[0],
            "posts": int(parts[1]),
            "followers": int(parts[2]),
            "following": int(parts[3]),
            "category": parts[4]
        }
        users.append(user)

    return users
users = parse_users(raw_data)
print(users)

