# SkyConnect Airlines — Sistema Base (Hito 3)

Sistema base para el Hito 3 del curso Ingenieria de Software.
El objetivo es analizar, medir y optimizar el rendimiento bajo alta concurrencia
implementando Redis como capa de cache, Prometheus y Grafana como observabilidad.

## Requisitos

- Docker Desktop >= 4.x
- Docker Compose v2

## Levantar el entorno completo

```bash
# Todos los servicios (incluyendo Redis, Prometheus y Grafana)
docker compose --profile cache up --build
```

| Servicio    | URL                          |
|-------------|------------------------------|
| Frontend    | http://localhost:3000        |
| Backend API | http://localhost:8000        |
| API Docs    | http://localhost:8000/docs   |
| Locust      | http://localhost:8089        |
| Redis       | localhost:6379               |
| Prometheus  | http://localhost:9090        |
| Grafana     | http://localhost:3001 (admin/admin) |

## Ejecutar pruebas de carga comparativas

Las pruebas requieren **2 escenarios**: sin Redis (`before`) y con Redis (`after`).

### Escenario BEFORE (sin cache Redis)

```bash
# 1. Asegura que Redis NO este corriendo
docker compose stop redis

# 2. Levanta backend + base de datos (sin Redis)
docker compose up -d db backend

# 3. Ejecuta Locust headless durante 5 minutos con 1000 usuarios
docker compose run --rm locust \
  -f locustfile.py \
  --host=http://backend:8000 \
  --users 1000 \
  --spawn-rate 50 \
  --run-time 5m \
  --headless \
  --csv=results/before
```

### Escenario AFTER (con cache Redis)

```bash
# 1. Activa Redis
docker compose --profile cache up -d redis

# 2. Reinicia backend para que se conecte a Redis
docker compose restart backend

# 3. Ejecuta Locust headless durante 5 minutos con 1000 usuarios
docker compose run --rm locust \
  -f locustfile.py \
  --host=http://backend:8000 \
  --users 1000 \
  --spawn-rate 50 \
  --run-time 5m \
  --headless \
  --csv=results/after
```

Los resultados quedan en `locust/results/`:
- `before_stats.csv` — estadisticas sin cache
- `after_stats.csv` — estadisticas con cache

## Estrategia de cache Redis

| Endpoint      | Clave Redis              | TTL    | Justificacion                       |
|---------------|--------------------------|--------|-------------------------------------|
| GET /flights  | skyconnect:flights:v1    | 60 s   | Datos volatiles (reservas en curso) |
| GET /routes   | skyconnect:routes:v1     | 300 s  | Datos estaticos (cambios raros)     |
| GET /aircraft | skyconnect:aircraft:v1   | 300 s  | Catalogo sin cambios frecuentes     |

**Invalidacion:** Por TTL. Al expirar el TTL, la siguiente solicitud consulta
PostgreSQL y reescribe la clave en Redis. Este enfoque _lazy expiration_ es
adecuado porque las rutas y aeronaves son virtualmente inmutables durante la
operacion normal, y para vuelos un TTL de 60 s mantiene la consistencia
aceptable durante eventos como Cyber Day.

## Estructura del proyecto

```
skyconnect/
  backend/
    app/
      main.py          Punto de entrada FastAPI
      models.py        Modelos SQLAlchemy
      schemas.py       Esquemas Pydantic
      database.py      Conexion a PostgreSQL
      cache.py         Capa de cache Redis (flights, routes, aircraft)
      metrics.py       Metricas Prometheus (cache hits/misses)
      routers/
        flights.py     Endpoint GET /flights (cacheado)
        routes.py      Endpoint GET /routes (cacheado)
        aircraft.py    Endpoint GET /aircraft (cacheado)
  frontend/            React + Vite + Bootstrap
  db/
    init.sql           Esquema + seed (3 aviones, 8 rutas, 200 vuelos, 500 reservas)
  locust/
    locustfile.py      Script de pruebas de carga
    results/           Resultados CSV de Locust
  monitoring/
    grafana/
      datasources/     Datasource de Prometheus
      dashboards/      Dashboard de referencia
    prometheus/
      prometheus.yml   Configuracion de scraping
  docker-compose.yml
```

## Metricas expuestas

- `skyconnect_http_request_duration_seconds` — latencia por endpoint
- `skyconnect_http_requests_total` — throughput por endpoint
- `skyconnect_flights_cache_hits_total` — cache hits de /flights
- `skyconnect_flights_cache_misses_total` — cache misses de /flights
- `skyconnect_routes_cache_hits_total` — cache hits de /routes
- `skyconnect_routes_cache_misses_total` — cache misses de /routes
- `skyconnect_aircraft_cache_hits_total` — cache hits de /aircraft
- `skyconnect_aircraft_cache_misses_total` — cache misses de /aircraft

Grafana queda provisionado con un dashboard base para seguir p95, RPS, cache hit
ratio, CPU y memoria del contenedor del backend.

## Datos precargados

| Tabla     | Registros |
|-----------|-----------|
| aircraft  | 3         |
| routes    | 8         |
| flights   | 200       |
| bookings  | ~500      |

La ocupacion de los vuelos varia segun proximidad:
vuelos proximos (<=7 dias) tienen entre 50-85% de asientos ocupados,
vuelos lejanos (>30 dias) entre 2-12%.

---

> **Instrucciones completas** en el documento `hito3.tex` / `hito3.pdf`.
