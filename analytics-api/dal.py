#1

def get_alerts_by_border_and_priority(coll):
    res = coll.find({"$project": { "border":1, "priority": 1}}).sort({"priority": -1})
    return list(res)
#2

def get_top_urgent_zones(coll):
    res = coll.find()

    return list(res)

#3

def get_distance_distribution(coll):
    res = coll.find()
    return list(res)

#4

def get_low_visibility_high_activity(coll):
    res = coll.find()
    return list(res)

#5

def get_hot_zones(coll):
    res = coll.find()
    return list(res)