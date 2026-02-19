from fastapi import APIRouter
from dal import get_alerts_by_border_and_priority, get_distance_distribution, get_hot_zones, get_low_visibility_high_activity, get_top_urgent_zones 
from mongo_connection import orders_col

router = APIRouter()

@router.get("/analytics/alerts-by-border-and-priority")
def alerts_by_border_and_priority():
    return get_alerts_by_border_and_priority(orders_col)


@router.get("/analytics/top-urgent-zones")
def top_urgent_zones():
    return get_top_urgent_zones(orders_col)


@router.get("/analytics/distance-distribution")
def distance_distribution():
    return get_distance_distribution(orders_col)

@router.get("/analytics/low-visibility-high-activity")
def low_visibility_high_activity():
    return get_low_visibility_high_activity(orders_col)

@router.get("/analytics/hot-zones")
def hot_zones():
    return get_hot_zones(orders_col)