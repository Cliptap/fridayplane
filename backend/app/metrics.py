from prometheus_client import Counter, Gauge, Histogram

REQUEST_COUNT = Counter(
    "skyconnect_http_requests_total",
    "HTTP requests processed by SkyConnect",
    ["method", "path", "status"],
)

REQUEST_DURATION = Histogram(
    "skyconnect_http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["method", "path"],
    buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2, 5),
)

FLIGHTS_CACHE_HITS = Counter(
    "skyconnect_flights_cache_hits_total",
    "Number of cache hits for GET /flights",
)

FLIGHTS_CACHE_MISSES = Counter(
    "skyconnect_flights_cache_misses_total",
    "Number of cache misses for GET /flights",
)

FLIGHTS_CACHE_STATE = Gauge(
    "skyconnect_flights_cache_state",
    "1 when the flights payload is present in Redis, 0 otherwise",
)

ROUTES_CACHE_HITS = Counter(
    "skyconnect_routes_cache_hits_total",
    "Number of cache hits for GET /routes",
)

ROUTES_CACHE_MISSES = Counter(
    "skyconnect_routes_cache_misses_total",
    "Number of cache misses for GET /routes",
)

ROUTES_CACHE_STATE = Gauge(
    "skyconnect_routes_cache_state",
    "1 when the routes payload is present in Redis, 0 otherwise",
)

AIRCRAFT_CACHE_HITS = Counter(
    "skyconnect_aircraft_cache_hits_total",
    "Number of cache hits for GET /aircraft",
)

AIRCRAFT_CACHE_MISSES = Counter(
    "skyconnect_aircraft_cache_misses_total",
    "Number of cache misses for GET /aircraft",
)

AIRCRAFT_CACHE_STATE = Gauge(
    "skyconnect_aircraft_cache_state",
    "1 when the aircraft payload is present in Redis, 0 otherwise",
)