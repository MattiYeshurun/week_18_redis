#1

def get_alerts_by_border_and_priority(coll):
    res = coll.find({"$project": { "border":1, "priority": 1}}).sort({"priority": -1})
    return list(res)
#2

def get_top_urgent_zones(coll):
    res = coll.find({"$and":[{"age":{"$gte":30,"$lte":45}},{"job_role.title":{"$in":["Engineer","Specialist"]}}]},
                {"_id":0})

    return list(res)

#3

def get_distance_distribution(coll):
    res = coll.find({"job_role.department":{"$ne":"HR"}},{"_id":0}).limit(7).sort({"years_at_company":-1})
    return list(res)

#4

def getlow_visibility_high_activity(coll):
    res = coll.find({'$or':[{"age":{"$gt":50}},{"years_at_company":{"$lt":3}}]},
                    {"employee_id":1,"name":1,"age":1,"years_at_company":1,"_id":0})
    return list(res)

#5

def get_hot_zones(coll):
    res = coll.find({"$and":[{"job_role.title":"Manager"},
                             {"job_role.department":{"$nin":["Sales","Marketing"]}}]},
                            {"_id":0})
    return list(res)