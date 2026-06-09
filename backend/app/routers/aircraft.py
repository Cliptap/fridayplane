from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..cache import aircraft_cache_key, safe_get_json, safe_set_json
from ..database import get_db
from ..models import Aircraft
from ..metrics import AIRCRAFT_CACHE_HITS, AIRCRAFT_CACHE_MISSES, AIRCRAFT_CACHE_STATE
from ..schemas import AircraftOut

router = APIRouter(prefix="/aircraft", tags=["aircraft"])


@router.get("", response_model=list[AircraftOut])
def get_aircraft(db: Session = Depends(get_db)):
    cached_payload = safe_get_json(aircraft_cache_key())
    if cached_payload is not None:
        AIRCRAFT_CACHE_HITS.inc()
        AIRCRAFT_CACHE_STATE.set(1)
        return cached_payload

    AIRCRAFT_CACHE_MISSES.inc()
    rows = db.query(Aircraft).order_by(Aircraft.id).all()
    payload = [AircraftOut.model_validate(r).model_dump(mode="json") for r in rows]
    AIRCRAFT_CACHE_STATE.set(1 if safe_set_json(aircraft_cache_key(), payload, ttl_seconds=300) else 0)
    return payload
