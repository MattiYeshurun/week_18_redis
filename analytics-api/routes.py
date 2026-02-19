from fastapi import APIRouter
from dal import get_alerts_by_border_and_priority, get_top_urgent_zones 
from mongo_connection import orders_col

router = APIRouter()

@router.get("/analytics/alerts-by-border-and-priority")
def alerts_by_border_and_priority():
    return get_alerts_by_border_and_priority(orders_col)


@router.get("/analytics/top-urgent-zones")
def top_urgent_zones():
    return get_top_urgent_zones(orders_col)

