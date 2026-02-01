activities = [
    {"name": "gym", "type": "positive", "points": 5},
    {"name": "junk_food", "type": "negative", "points": 3},
    {"name": "reading", "type": "positive", "points": 4},
    {"name": "smoking", "type": "negative", "points": 6},
    {"name": "gym", "type": "positive", "points": 5},
]



def calculate_stats(activities):
    positive_points = 0
    negative_points = 0
    by_activities = {}

    for item in activities:
        name = item["name"]
        types = item["type"]
        points = item["points"]
        if types == "positive":
            positive_points += points
        else:
            negative_points += points

        if name not in by_activities:
            by_activities[name] = 0
        if types == "positive":
            by_activities[name] += points
        else:
            by_activities[name] -= points

    score = positive_points - negative_points
    
        


            
        
calculate_stats(activities)

