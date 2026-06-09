from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..cache import routes_cache_key, safe_get_json, safe_set_json
from ..database import get_db
from ..models import Route
from ..metrics import ROUTES_CACHE_HITS, ROUTES_CACHE_MISSES, ROUTES_CACHE_STATE
from ..schemas import RouteOut

router = APIRouter(prefix="/routes", tags=["routes"])


@router.get("", response_model=list[RouteOut])
def get_routes(db: Session = Depends(get_db)):
    cached_payload = safe_get_json(routes_cache_key())
    if cached_payload is not None:
        ROUTES_CACHE_HITS.inc()
        ROUTES_CACHE_STATE.set(1)
        return cached_payload

    ROUTES_CACHE_MISSES.inc()
    rows = db.query(Route).order_by(Route.id).all()
    payload = [RouteOut.model_validate(r).model_dump(mode="json") for r in rows]
    ROUTES_CACHE_STATE.set(1 if safe_set_json(routes_cache_key(), payload, ttl_seconds=300) else 0)
    return payload
