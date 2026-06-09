| Hito | 3 ù SkyConnect |              | Airlines |            |     |               |      |             |                   | IngenierÝa | de Software |
| ---- | -------------- | ------------ | -------- | ---------- | --- | ------------- | ---- | ----------- | ----------------- | ---------- | ----------- |
|      |                |              |          |            |     | HITO          |      | 3           |                   |            |             |
|      |                | Optimizaci¾n |          |            | y   | Escalabilidad |      | de          | una Plataforma    |            |             |
|      |                | de Venta     |          | de Pasajes |     | AÚreos        | bajo |             | Alta Concurrencia |            |             |
|      |                |              |          | Curso:     |     | IngenierÝa    |      | de Software |                   |            |             |
1. Antecedentes
Durante eventos masivos de comercio electr¾nico como Cyber Day o Black Friday, las
plataformas de venta de pasajes aÚreos experimentan incrementos significativos en la can-
tidaddeusuariosconcurrentes.Estasituaci¾ngeneradesafÝosimportantesenrendimiento,
| disponibilidad |     | y escalabilidad |     |     | de los | sistemas | informßticos. |     |     |     |     |
| -------------- | --- | --------------- | --- | --- | ------ | -------- | ------------- | --- | --- | --- | --- |
La empresa ficticia SkyConnect Airlines ha detectado que su plataforma presenta
tiempos de respuesta inaceptables cuando miles de usuarios intentan consultar vuelos
simultßneamente, afectando la experiencia de compra y provocando pÚrdidas econ¾micas
directas.
Cada equipo recibirß un sistema base completamente funcional y dockerizado.
El trabajo consiste en analizar sus limitaciones bajo carga, identificar cuellos de botella
y aplicar optimizaciones medibles, documentando cada decisi¾n tÚcnica y econ¾mica.
| 2.  | Objetivo |     | General |     |     |     |     |     |     |     |     |
| --- | -------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
Analizar, medir y optimizar el rendimiento de una plataforma de venta de pasajes
aÚreos bajo condiciones de alta concurrencia, justificando tÚcnica y econ¾micamente las
| mejoras | implementadas. |              |             |     |             |     |       |         |     |     |     |
| ------- | -------------- | ------------ | ----------- | --- | ----------- | --- | ----- | ------- | --- | --- | --- |
| 3.      | Objetivos      |              | EspecÝficos |     |             |     |       |         |     |     |     |
|         | Al finalizar   | la actividad |             | los | estudiantes |     | serßn | capaces | de: |     |     |
Identificar y cuantificar cuellos de botella presentes en una arquitectura web real.
Implementar mecanismos de cachÚ utilizando Redis con estrategias de invalidaci¾n
adecuadas.
Aplicar herramientas de observabilidad (Prometheus y Grafana) para medir el im-
|     | pacto   | de las mejoras. |     |         |     |       |               |     |             |     |     |
| --- | ------- | --------------- | --- | ------- | --- | ----- | ------------- | --- | ----------- | --- | --- |
|     | Dise±ar | y ejecutar      |     | pruebas | de  | carga | reproducibles |     | con Locust. |     |     |
Comparar mÚtricas objetivas antes y despuÚs de cada optimizaci¾n.
Justificar tÚcnica y econ¾micamente las decisiones de arquitectura adoptadas.
Pßgina 1

| Hito | 3       | ù SkyConnect |     | Airlines |           |     |     |     | IngenierÝa | de Software |
| ---- | ------- | ------------ | --- | -------- | --------- | --- | --- | --- | ---------- | ----------- |
| 4.   | Sistema |              |     | Base     | Entregado |     |     |     |            |             |
Cada equipo recibirß una aplicaci¾n completamente funcional y dockerizada. No se
requiere implementar funcionalidad nueva de negocio: el trabajo se centra en
| medir, |               | optimizar  | y           | documentar. |               |             |                |             |      |     |
| ------ | ------------- | ---------- | ----------- | ----------- | ------------- | ----------- | -------------- | ----------- | ---- | --- |
| 4.1.   |               | Stack      | tecnol¾gico |             |               |             |                |             |      |     |
|        | Frontend:     |            | React       | +           | Axios         | + Bootstrap |                |             |      |     |
|        | Backend:      |            | FastAPI     |             | (Python)      | +           | SQLAlchemy     | (ORM)       |      |     |
|        | Base          | de         | datos:      | PostgreSQL  |               |             |                |             |      |     |
|        | Orquestaci¾n: |            |             | Docker      | Compose       |             |                |             |      |     |
| 4.2.   |               | Estructura |             | del         | proyecto      |             |                |             |      |     |
|        |               |            | Listing     |             | 1: Estructura |             | de directorios | del sistema | base |     |
skyconnect/
1
backend/
2
app/
3
| 4   |     | main.py   |     |     | #   | Punto   | de entrada | FastAPI |     |     |
| --- | --- | --------- | --- | --- | --- | ------- | ---------- | ------- | --- | --- |
|     |     | models.py |     |     | #   | Modelos | SQLAlchemy |         |     |     |
5
|     |     | schemas.py |     |     | #   | Esquemas | Pydantic |     |     |     |
| --- | --- | ---------- | --- | --- | --- | -------- | -------- | --- | --- | --- |
6
| 7   |     | database.py |     |     | #   | Conexion | a PostgreSQL |     |     |     |
| --- | --- | ----------- | --- | --- | --- | -------- | ------------ | --- | --- | --- |
routers/
8
|     |     | flights.py |     |     | #   | Endpoint | GET | /flights |     |     |
| --- | --- | ---------- | --- | --- | --- | -------- | --- | -------- | --- | --- |
9
|     |     | routes.py |     |     | #   | Endpoint | GET | /routes |     |     |
| --- | --- | --------- | --- | --- | --- | -------- | --- | ------- | --- | --- |
10
|     |     | aircraft.py |     |     | #   | Endpoint | GET | /aircraft |     |     |
| --- | --- | ----------- | --- | --- | --- | -------- | --- | --------- | --- | --- |
11
requirements.txt
12
Dockerfile
13
14 frontend/
src/
15
App.jsx
16
| 17  |     | components/ |     |     |     |     |     |     |     |     |
| --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
FlightSearch.jsx
18
FlightList.jsx
19
Dockerfile
20
21 db/
|     | init.sql |     |     |     | #   | Script | de inicializacion |     | y seed | de datos |
| --- | -------- | --- | --- | --- | --- | ------ | ----------------- | --- | ------ | -------- |
22
docker-compose.yml
23
24 locust/
|     | locustfile.py |     |     |     | #   | Script | base | de pruebas | de carga |     |
| --- | ------------- | --- | --- | --- | --- | ------ | ---- | ---------- | -------- | --- |
25
| 4.3. |     | Levantar |     | el sistema |     | base |     |     |     |     |
| ---- | --- | -------- | --- | ---------- | --- | ---- | --- | --- | --- | --- |
Pßgina 2

| Hito 3   | ù SkyConnect |             |         | Airlines |             |         |               |            | IngenierÝa | de Software |
| -------- | ------------ | ----------- | ------- | -------- | ----------- | ------- | ------------- | ---------- | ---------- | ----------- |
|          |              |             | Listing |          | 2: Comandos |         | para levantar | el entorno |            |             |
| # Clonar | el           | repositorio |         |          | del         | sistema | base          |            |            |             |
1
| git clone |     | <url-repositorio-base> |     |     |     |     |     |     |     |     |
| --------- | --- | ---------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
2
3 cd skyconnect
4
| # Levantar |     | todos | los |     | servicios |     |     |     |     |     |
| ---------- | --- | ----- | --- | --- | --------- | --- | --- | --- | --- | --- |
5
| docker | compose |     | up  | --build |     |     |     |     |     |     |
| ------ | ------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
6
7
| # Verificar |     | que | los | servicios |     | estan | activos |     |     |     |
| ----------- | --- | --- | --- | --------- | --- | ----- | ------- | --- | --- | --- |
8
| docker | compose |     | ps  |     |     |     |     |     |     |     |
| ------ | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
9
10
| # Acceder |     | a la | aplicacion |     |     |     |     |     |     |     |
| --------- | --- | ---- | ---------- | --- | --- | --- | --- | --- | --- | --- |
11
| # Frontend: |     | http://localhost:3000 |     |     |     |     |     |     |     |     |
| ----------- | --- | --------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
12
| 13 # Backend: |       | http://localhost:8000      |     |     |     |     |     |     |     |     |
| ------------- | ----- | -------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
| # API         | Docs: | http://localhost:8000/docs |     |     |     |     |     |     |     |     |
14
| 4.4.              | Arquitectura |     |     | inicial             |      |     |                   |         |     |     |
| ----------------- | ------------ | --- | --- | ------------------- | ---- | --- | ----------------- | ------- | --- | --- |
| +---------------+ |              |     |     |                     | HTTP |     | +---------------+ |         |     |     |
| |                 |              |     | |   | ------------------> |      |     | |                 |         | |   |     |
| | React           |              |     | |   |                     |      |     | |                 | FastAPI | |   |     |
| | (Frontend)      |              |     | |   | <------------------ |      |     | | (Backend)       |         | |   |     |
| |                 |              |     | |   |                     | JSON |     | |                 |         | |   |     |
| +---------------+ |              |     |     |                     |      |     | +-------+-------+ |         |     |     |
|
|     |     |     |     |     |     |     | SQL | queries |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- |
|
+-------v-------+
|     |     |     |     |     |     |     | |            |     | |   |     |
| --- | --- | --- | --- | --- | --- | --- | ------------ | --- | --- | --- |
|     |     |     |     |     |     |     | | PostgreSQL |     | |   |     |
|     |     |     |     |     |     |     | |            |     | |   |     |
+---------------+
| Problema |         | observable |          |     |              |     |                   |     |                   |     |
| -------- | ------- | ---------- | -------- | --- | ------------ | --- | ----------------- | --- | ----------------- | --- |
| Cada     | request | al         | endpoint |     |              |     | ejecuta m·ltiples |     | sobre PostgreSQL, |     |
|          |         |            |          |     | GET /flights |     |                   |     | JOIN              |     |
incluyendo cßlculo dinßmico de asientos disponibles. Con alta concurrencia, la base
de datos se convierte en el cuello de botella principal, degradando el tiempo de
| respuesta |              | significativamente. |     |          |     |              |     |     |     |     |
| --------- | ------------ | ------------------- | --- | -------- | --- | ------------ | --- | --- | --- | --- |
| 4.5.      | Arquitectura |                     |     | objetivo |     | (referencia) |     |     |     |     |
La siguiente arquitectura es una referencia orientativa. Cada equipo puede proponer
| variaciones       | fundamentadas. |     |                        |     |      |     |                   |     |     |     |
| ----------------- | -------------- | --- | ---------------------- | --- | ---- | --- | ----------------- | --- | --- | --- |
| +---------------+ |                |     |                        |     | HTTP |     | +---------------+ |     |     |     |
| | React           |                |     | | ===================> |     |      |     | | FastAPI         |     | |   |     |
| | (Frontend)      |                |     | | <=================   |     |      |     | | (Backend)       |     | |   |     |
| +---------------+ |                |     |                        |     |      |     | +---+---+---+--+  |     |     |     |
Pßgina 3

| Hito | 3 ù | SkyConnect |     | Airlines |     |       |               |     |            |         | IngenierÝa | de Software |
| ---- | --- | ---------- | --- | -------- | --- | ----- | ------------- | --- | ---------- | ------- | ---------- | ----------- |
|      |     |            |     |          |     |       |               | |   | |          | |       |            |             |
|      |     |            |     |          |     | Cache | MISS          | |   | |          | | Cache | HIT        |             |
|      |     |            |     |          |     |       |               | v   | |          | v       |            |             |
|      |     |            |     |          |     |       | +-----+       |     | | +------+ |         |            |             |
|      |     |            |     |          |     |       | | PostgreSQL| |     |            | Redis   | |          |             |
|      |     |            |     |          |     |       | |             |     | | |        |         | |          |             |
|      |     |            |     |          |     |       | +---------+   |     | +------+   |         |            |             |
^
|     |     |     |     |     |     |     |     | Prometheus |     |     | scrape |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- | ------ | --- |
|
+-----+------+
|     |     |     |     |     |     |     |     |     | |   | Grafana |     | |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- |
+------------+
| 5.   | Descripci¾n |             |               |             | del Dominio           |         | de          | Negocio         |               |       |                 |     |
| ---- | ----------- | ----------- | ------------- | ----------- | --------------------- | ------- | ----------- | --------------- | ------------- | ----- | --------------- | --- |
| 5.1. | Aeronaves   |             |               | disponibles |                       |         |             |                 |               |       |                 |     |
|      | Modelo      |             |               |             | Capacidad             |         | (pasajeros) |                 | Operaci¾n     |       |                 |     |
|      | Airbus      | A320        |               |             |                       |         | 180         |                 | Nacional      |       |                 |     |
|      | Boeing      | 737-800     |               |             |                       |         | 189         |                 | Nacional      |       | e internacional |     |
|      | Boeing      | 787         | Dreamliner    |             |                       |         | 296         |                 | Internacional |       |                 |     |
| 5.2. | Rutas       |             |               |             |                       |         |             |                 |               |       |                 |     |
|      |             |             | Rutas         |             | nacionales            |         | Rutas       | internacionales |               |       |                 |     |
|      |             |             | Santiago      |             | û Antofagasta         |         | Santiago    | û               | Buenos        | Aires |                 |     |
|      |             |             | Santiago      |             | û Concepci¾n          |         | Santiago    | û               | Lima          |       |                 |     |
|      |             |             | Santiago      |             | û Puerto              | Montt   | Santiago    | û               | SÒo           | Paulo |                 |     |
|      |             |             | Santiago      |             | û Punta               | Arenas  | Santiago    | û               | Miami         |       |                 |     |
| 5.3. | Datos       |             | precargados   |             |                       | (seed)  |             |                 |               |       |                 |     |
|      | El script   | db/init.sql |               |             | pobla                 | la base | de datos    | con:            |               |       |                 |     |
|      | 3 registros |             | de            | aeronaves.  |                       |         |             |                 |               |       |                 |     |
|      | 8 rutas     |             | (4 nacionales |             | + 4 internacionales). |         |             |                 |               |       |                 |     |
200 vuelos programados con fechas de salida, precios y estado de ocupaci¾n.
|     | 500      | reservas |     | existentes | distribuidas |     | entre los | vuelos. |     |     |     |     |
| --- | -------- | -------- | --- | ---------- | ------------ | --- | --------- | ------- | --- | --- | --- | --- |
| 6.  | Problema |          |     | de         | Negocio      |     |           |         |     |     |     |     |
Durante un evento Cyber Day, miles de usuarios acceden simultßneamente al sistema
| para | buscar      | vuelos |         | y comprar | tickets. |     |     |     |     |     |     |     |
| ---- | ----------- | ------ | ------- | --------- | -------- | --- | --- | --- | --- | --- | --- | --- |
|      | El endpoint |        | crÝtico | es:       |          |     |     |     |     |     |     |     |
Pßgina 4

|     | Hito 3 | ù SkyConnect |     |     | Airlines |     |     |     |     | IngenierÝa | de Software |
| --- | ------ | ------------ | --- | --- | -------- | --- | --- | --- | --- | ---------- | ----------- |
1 GET /flights
|     | Este | endpoint |         | ejecuta | la siguiente |     | consulta | (simplificada): |          |       |     |
| --- | ---- | -------- | ------- | ------- | ------------ | --- | -------- | --------------- | -------- | ----- | --- |
|     |      |          | Listing |         | 3: Consulta  | del | endpoint | /flights        | (versi¾n | base) |     |
1 SELECT
f.id,
2
f.departure_date,
3
f.price,
4
5 r.origin,
r.destination,
6
|     | a.model |     | AS  | aircraft, |     |     |     |     |     |     |     |
| --- | ------- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
7
8 a.capacity,
|     | (a.capacity |     |     | -   | COUNT(b.id)) |     | AS  | available_seats |     |     |     |
| --- | ----------- | --- | --- | --- | ------------ | --- | --- | --------------- | --- | --- | --- |
9
|     | FROM | flights | f   |     |     |     |     |     |     |     |     |
| --- | ---- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
10
|     | JOIN | routes | r   | ON f.route_id |     | =   | r.id |     |     |     |     |
| --- | ---- | ------ | --- | ------------- | --- | --- | ---- | --- | --- | --- | --- |
11
| 12  | JOIN | aircraft |          | a ON | f.aircraft_id    |     |     | = a.id |     |     |     |
| --- | ---- | -------- | -------- | ---- | ---------------- | --- | --- | ------ | --- | --- | --- |
|     | LEFT | JOIN     | bookings |      | b ON b.flight_id |     |     | = f.id |     |     |     |
13
|     | GROUP | BY f.id, |     | r.id, | a.id |     |     |     |     |     |     |
| --- | ----- | -------- | --- | ----- | ---- | --- | --- | --- | --- | --- | --- |
14
| 15  | ORDER | BY f.departure_date; |      |     |              |     |     |     |     |     |     |
| --- | ----- | -------------------- | ---- | --- | ------------ | --- | --- | --- | --- | --- | --- |
|     | ┐Por  | quÚ                  | esto | es  | un problema? |     |     |     |     |     |     |
Bajo 1.000 usuarios concurrentes, esta consulta se ejecuta centenares de veces por
segundo. PostgreSQL no puede escalar linealmente con ese volumen de lecturas
idÚnticas, generando aumento de latencia, timeouts y eventual indisponibilidad del
servicio.
|     | 7.  | Simulaci¾n |     |     | de Alta |     | Concurrencia |     |     |     |     |
| --- | --- | ---------- | --- | --- | ------- | --- | ------------ | --- | --- | --- | --- |
El repositorio incluye un script base de Locust listo para ejecutar.
|     | 7.1. | Script | base    |     | (referencia)            |     |       |          |                |     |     |
| --- | ---- | ------ | ------- | --- | ----------------------- | --- | ----- | -------- | -------------- | --- | --- |
|     |      |        | Listing |     | 4: locust/locustfile.py |     |       | ù script | base entregado |     |     |
|     | from | locust | import  |     | HttpUser,               |     | task, | between  |                |     |     |
1
2
|     | class | SkyConnectUser(HttpUser): |     |     |     |     |     |     |     |     |     |
| --- | ----- | ------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
3
|     | wait_time |     |     | = between(1, |     | 3)  |     |     |     |     |     |
| --- | --------- | --- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
4
5
| 6   | @task(5) |     |     |     |     |     |     |     |     |     |     |
| --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
def search_flights(self):
7
self.client.get("/flights")
8
9
@task(2)
10
def get_routes(self):
11
self.client.get("/routes")
12
13
Pßgina 5

| Hito | 3 ù | SkyConnect |     | Airlines |     |     |     |     | IngenierÝa | de Software |
| ---- | --- | ---------- | --- | -------- | --- | --- | --- | --- | ---------- | ----------- |
@task(1)
14
| 15  | def | get_aircraft(self): |     |     |     |     |     |     |     |     |
| --- | --- | ------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
self.client.get("/aircraft")
16
|     |         |        |           | Listing | 5:  | Ejecutar prueba           | de  | carga |     |     |
| --- | ------- | ------ | --------- | ------- | --- | ------------------------- | --- | ----- | --- | --- |
| #   | Iniciar | Locust | (interfaz |         | web | en http://localhost:8089) |     |       |     |     |
1
| docker |     | compose | run | --rm | locust | \   |     |     |     |     |
| ------ | --- | ------- | --- | ---- | ------ | --- | --- | --- | --- | --- |
2
|     | locust | -f locustfile.py |     |     | \   |     |     |     |     |     |
| --- | ------ | ---------------- | --- | --- | --- | --- | --- | --- | --- | --- |
3
|     | --host=http://backend:8000 |     |     |     |     | \   |     |     |     |     |
| --- | -------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
4
|     | --users | 1000 | \   |     |     |     |     |     |     |     |
| --- | ------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
5
|     | --spawn-rate |     | 50  | \   |     |     |     |     |     |     |
| --- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
6
| 7   | --run-time |     | 5m \ |     |     |     |     |     |     |     |
| --- | ---------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
|     | --headless |     | \    |     |     |     |     |     |     |     |
8
--csv=results/before
9
| 7.2. | Requisitos |     |               | mÝnimos   | de     | las pruebas    |     |     |     |     |
| ---- | ---------- | --- | ------------- | --------- | ------ | -------------- | --- | --- | --- | --- |
|      | Usuarios   |     | concurrentes: |           | mÝnimo | 1.000.         |     |     |     |     |
|      | Duraci¾n:  |     | mÝnimo        | 5 minutos |        | por ejecuci¾n. |     |     |     |     |
Escenarios: al menos dos ejecuciones comparativas (antes y despuÚs de optimizar).
Exportaci¾n: resultados exportados en CSV y capturas de Grafana.
| 8.   | Requerimientos |     |     |     | Obligatorios |     |     |     |     |     |
| ---- | -------------- | --- | --- | --- | ------------ | --- | --- | --- | --- | --- |
| 8.1. | Implementaci¾n |     |     |     | de Redis     |     |     |     |     |     |
Cada equipo deberß integrar Redis como capa de cachÚ entre FastAPI y PostgreSQL.
| La  | implementaci¾n |     | debe | considerar: |     |     |     |     |     |     |
| --- | -------------- | --- | ---- | ----------- | --- | --- | --- | --- | --- | --- |
Cache de vuelos (GET /flights): resultado completo con TTL apropiado.
|     | Cache | de  | rutas | (GET | /routes): | datos relativamente |     | estßticos. |     |     |
| --- | ----- | --- | ----- | ---- | --------- | ------------------- | --- | ---------- | --- | --- |
Cache de aeronaves (GET /aircraft): catßlogo sin cambios frecuentes.
Estrategia de invalidaci¾n: definir y documentar cußndo y c¾mo se invalida cada
clave.
|     | GuÝa        | de implementaci¾n |             |     | Redis     |                     |     |     |     |     |
| --- | ----------- | ----------------- | ----------- | --- | --------- | ------------------- | --- | --- | --- | --- |
|     | 1. Agregar  |                   | el servicio |     | redis al  | docker-compose.yml. |     |     |     |     |
|     | 2. Instalar |                   | redis-py    | (o  | aioredis) | en el backend.      |     |     |     |     |
3. En cada endpoint, verificar primero la clave en Redis; si existe (cache hit),
retornar el valor; si no (cache miss), consultar PostgreSQL, almacenar en
|     | Redis | y   | retornar. |     |     |     |     |     |     |     |
| --- | ----- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
Pßgina 6

| Hito | 3 ù SkyConnect | Airlines |     |     |     |     |     | IngenierÝa | de Software |
| ---- | -------------- | -------- | --- | --- | --- | --- | --- | ---------- | ----------- |
4. Definir un TTL adecuado seg·n la volatilidad del dato (p.ej., 60 segundos
|     | para vuelos, | 300 para | rutas). |     |     |     |     |     |     |
| --- | ------------ | -------- | ------- | --- | --- | --- | --- | --- | --- |
5. Exponer una mÚtrica cache_hits_total y cache_misses_total para Pro-
metheus.
| 8.2. | Observabilidad |     |     |     |     |     |     |     |     |
| ---- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Es obligatorio implementar Prometheus y Grafana. Los dashboards deben mostrar
como mÝnimo:
|     | MÚtrica |     |     |     | Descripci¾n |     |     |     |     |
| --- | ------- | --- | --- | --- | ----------- | --- | --- | --- | --- |
Tiempo promedio de respuesta Latencia media del endpoint /flights
|     | Latencia    | P95                   |           |     | Percentil      | 95      | de tiempos     | de respuesta |     |
| --- | ----------- | --------------------- | --------- | --- | -------------- | ------- | -------------- | ------------ | --- |
|     | Requests    | por segundo           | (RPS)     |     | Throughput     |         | total del      | sistema      |     |
|     | Uso de      | CPU                   |           |     | Por contenedor |         | (backend,      | db, redis)   |     |
|     | Uso de      | memoria               |           |     | Por contenedor |         |                |              |     |
|     | Cache Hit   | Ratio                 |           |     | hits           | / (hits | + misses)      |              |     |
|     |             | Listing               | 6: Acceso | a   | los servicios  | de      | observabilidad |              |     |
| #   | Prometheus: | http://localhost:9090 |           |     |                |         |                |              |     |
1
| #   | Grafana: | http://localhost:3001 |     |     |     | (admin | /   | admin) |     |
| --- | -------- | --------------------- | --- | --- | --- | ------ | --- | ------ | --- |
2
| 9.  | Mejoras | Opcionales |     |     |     |     |     |     |     |
| --- | ------- | ---------- | --- | --- | --- | --- | --- | --- | --- |
Los equipos que implementen mejoras adicionales podrßn alcanzar la categorÝa So-
bresaliente en los criterios correspondientes. Se sugieren (pero no se limitan a):
Microservicio de b·squeda de vuelos desarrollado en Go (mayor throughput).
═ndicesadicionalesenPostgreSQL(p.ej.,Ýndicecompuestoenflights(route_id,
departure_date)).
Pool de conexiones con PgBouncer para reducir la presi¾n sobre PostgreSQL.
Balanceo de carga con Nginx o Traefik para escalar horizontalmente el backend.
Cache de segundo nivel con estrategia cache-aside o read-through.
Optimizaci¾n de consultas SQL: reescritura de la query con CTEs o vistas
materializadas.
|     | Rate limiting | para | proteger | el sistema |     | ante picos | an¾malos. |     |     |
| --- | ------------- | ---- | -------- | ---------- | --- | ---------- | --------- | --- | --- |
Alertas en Grafana configuradas con umbrales de SLA (p.ej., P95 >500 ms).
Pßgina 7

| Hito | 3 ù SkyConnect |       | Airlines |         |            |     |     | IngenierÝa | de Software |     |
| ---- | -------------- | ----- | -------- | ------- | ---------- | --- | --- | ---------- | ----------- | --- |
|      | Importante     | sobre | las      | mejoras | opcionales |     |     |            |             |     |
Cada mejora opcional debe estar respaldada por evidencia cuantitativa (mÚtricas
comparativas). No basta con implementar la mejora; es necesario demostrar su
|       | impacto     | con datos. |     |           |          |              |     |     |     |     |
| ----- | ----------- | ---------- | --- | --------- | -------- | ------------ | --- | --- | --- | --- |
| 10.   | Entregables |            |     |           |          |              |     |     |     |     |
| 10.1. | Repositorio |            |     | de c¾digo |          |              |     |     |     |     |
|       | Repositorio | Git        | con | el c¾digo | completo | y funcional. |     |     |     |     |
Archivo README.md con instrucciones de despliegue reproducibles.
|     |     |     |     | con todos | los | servicios | (backend, | frontend, | db, redis, | pro- |
| --- | --- | --- | --- | --------- | --- | --------- | --------- | --------- | ---------- | ---- |
docker-compose.yml
|     | metheus, | grafana, |     | locust). |     |     |     |     |     |     |
| --- | -------- | -------- | --- | -------- | --- | --- | --- | --- | --- | --- |
Archivos de configuraci¾n de Prometheus (prometheus.yml) y dashboards de Gra-
|     | fana exportados |     | en  | JSON. |     |     |     |     |     |     |
| --- | --------------- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
Resultados de las pruebas de carga en /results (CSV y capturas de pantalla).
| 10.2. | Documento  |      |         | tÚcnico        |           |     |            |     |     |     |
| ----- | ---------- | ---- | ------- | -------------- | --------- | --- | ---------- | --- | --- | --- |
|       | El informe | debe | incluir | los siguientes | apartados |     | numerados: |     |     |     |
1. Diagn¾stico inicial: descripci¾n del sistema base y sus limitaciones observadas.
2. Identificaci¾n de cuellos de botella: evidencia con mÚtricas previas a las opti-
mizaciones.
3. Arquitectura original: diagrama y descripci¾n del sistema recibido.
4. Arquitectura optimizada: diagrama y justificaci¾n de cada componente a±adido.
5. Mejoras implementadas: detalle tÚcnico de cada optimizaci¾n (quÚ, c¾mo, por
quÚ).
6. MÚtricas comparativas: tablas y grßficas antes/despuÚs para cada mejora.
7. Justificaci¾n econ¾mica: estimaci¾n de costos de infraestructura y beneficios ob-
tenidos.
8. Evaluaci¾n esfuerzo vs. beneficio: anßlisis crÝtico de quÚ mejoras aportaron mßs
|     | valor | relativo | al esfuerzo. |     |     |     |     |     |        |     |
| --- | ----- | -------- | ------------ | --- | --- | --- | --- | --- | ------ | --- |
|     |       |          |              |     |     |     |     |     | Pßgina | 8   |

| Hito  | 3 ù SkyConnect |     | Airlines   |     |     |     |     | IngenierÝa | de Software |
| ----- | -------------- | --- | ---------- | --- | --- | --- | --- | ---------- | ----------- |
| 10.3. | Diagramas      |     | requeridos |     |     |     |     |            |             |
Diagrama de casos de uso (flujo del usuario buscando y comprando un vuelo).
|     | Diagrama | de  | componentes |     | (arquitectura |     | original).   |     |     |
| --- | -------- | --- | ----------- | --- | ------------- | --- | ------------ | --- | --- |
|     | Diagrama | de  | componentes |     | (arquitectura |     | optimizada). |     |     |
DiagramadeflujodeunasolicitudGET /flightsconRedis(cachehitycachemiss).
Diagrama de secuencia del proceso de cachÚ (opcional, para Sobresaliente).
| 10.4. | Presentaci¾n    |           |               | oral   |               |          |              |     |     |
| ----- | --------------- | --------- | ------------- | ------ | ------------- | -------- | ------------ | --- | --- |
|       |                 |           | Instancia     |        |               |          | Tiempo       |     |     |
|       |                 |           | Exposici¾n    |        |               |          | 15 minutos   |     |     |
|       |                 |           | Preguntas     |        | del           | docente  | 5 minutos    |     |     |
|       |                 |           | Total         |        |               |          | 20 minutos   |     |     |
|       | La presentaci¾n |           | debe incluir  |        | evidencia     | en       | vivo de:     |     |     |
|       | Sistema         | corriendo | con           | Docker | Compose.      |          |              |     |     |
|       | Dashboards      | de        | Grafana       | con    | mÚtricas      | activas. |              |     |     |
|       | Prueba          | de carga  | en ejecuci¾n  |        | (o resultados |          | exportados). |     |     |
|       | Comparaci¾n     |           | antes/despuÚs |        | con           | mÚtricas | concretas.   |     |     |
Pßgina 9

| Hito 3 | ù SkyConnect | Airlines      |     |     | IngenierÝa | de Software |     |
| ------ | ------------ | ------------- | --- | --- | ---------- | ----------- | --- |
| 11.    | R·brica      | de Evaluaci¾n |     |     |            |             |     |
Cada criterio se eval·a en una escala de 1 a 4 puntos seg·n el nivel alcanzado.
Criterio Insuficiente (1) Bßsico (2) Competente Sobresaliente
(3) (4)
Diagn¾stico del No identifica pro- Identifica proble- Identifica correc- Anßlisis profun-
problema blemas relevantes mas de forma su- tamente los cue- do, mÚtricas ob-
ni presenta mÚ- perficial sin evi- llos de botella y jetivas, compara-
tricas iniciales. dencia cuantita- los respalda con ci¾n con estßnda-
|     |     |     | tiva. | mÚtricas. |     | res de la indus- |     |
| --- | --- | --- | ----- | --------- | --- | ---------------- | --- |
tria.
Implementaci¾n No implemen- Implementaci¾n Redis implemen- Redis optimi-
de Redis ta Redis o no parcial; solo tado y funcional zado: m·ltiples
funciona en el un endpoint con TTL y estra- estrategias de ca-
entorno Docker. usa cachÚ o la tegia de invalida- chÚ, mÚtricas de
|     |     |     | invalidaci¾n | es ci¾n documenta- |     | hit/miss, anßlisis |     |
| --- | --- | --- | ------------ | ------------------ | --- | ------------------ | --- |
|     |     |     | incorrecta.  | dos.               |     | de TTL ¾ptimo.     |     |
Observabilidad No existen mÚtri- Dashboards pre- Dashboards fun- Observabilidad
(Prometheus + casnidashboards sentes pero in- cionales con to- completa con
Grafana) operativos. completos; faltan das las mÚtricas alertas configu-
|     |     |     | mÚtricas | crÝticas. mÝnimas | requeri- | radas, anßlisis |     |
| --- | --- | --- | -------- | ----------------- | -------- | --------------- | --- |
|     |     |     |          | das.              |          | de tendencias   | y   |
|     |     |     |          |                   |          | correlaci¾n     | de  |
mÚtricas.
Pruebasdecarga No realiza Pruebas ejecuta- Pruebascorrecta- Pruebas riguro-
(Locust) pruebas o no das con menos mente ejecutadas sas con m·ltiples
documenta los usuarios o tiem- (?1.000 usuarios, escenarios, anß-
|     |     | parßmetros  | podelmÝnimore- | ?5 min)   | y docu- | lisis estadÝstico |     |
| --- | --- | ----------- | -------------- | --------- | ------- | ----------------- | --- |
|     |     | utilizados. | querido.       | mentadas. |         | y comparaci¾n     |     |
detallada.
MÚtricas compa- No presenta Comparaci¾n Comparaadecua- Comparaci¾n
rativas comparaci¾n parcial o sin damente las mÚ- exhaustiva con
entre sistema datos suficien- tricas clave antes grßficas, tablas y
base y sistema tes para sacar ydespuÚsdecada anßlisis estadÝs-
|     |     | optimizado. | conclusiones. | optimizaci¾n. |     | tico por mejora |     |
| --- | --- | ----------- | ------------- | ------------- | --- | --------------- | --- |
implementada.
Justificaci¾n No existe anßlisis Anßlisis superfi- Estimaci¾n razo- Anßlisis s¾lido
econ¾mica econ¾mico. cial sin cuantifi- nada de costos de con proyecci¾n
|     |     |     | caci¾n         | de costos infraestructura | y         | financiera, cßlcu- |     |
| --- | --- | --- | -------------- | ------------------------- | --------- | ------------------ | --- |
|     |     |     | ni beneficios. | ahorro                    | obtenido. | lo de ROI          | y   |
|     |     |     |                |                           |           | comparaci¾n        | de  |
alternativas.
|     |     |     |     |     |     | Pßgina | 10  |
| --- | --- | --- | --- | --- | --- | ------ | --- |

| Hito 3 | ù SkyConnect |     | Airlines |     |     |     |     | IngenierÝa |     | de Software |     |
| ------ | ------------ | --- | -------- | --- | --- | --- | --- | ---------- | --- | ----------- | --- |
Criterio Insuficiente (1) Bßsico (2) Competente Sobresaliente
|     |     |     |     |     |     |     | (3) |     | (4) |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Esfuerzo vs. be- No analiza la re- Menciona las me- Analiza adecua- Evaluaci¾n es-
neficio laci¾n entre el es- joras implemen- damente quÚ me- tratÚgica con
fuerzoinvertidoy tadas sin anßlisis joras fueron mßs priorizaci¾n fun-
|     |     |     | los resultados. |     | crÝtico. |     | rentables | en rela-     | damentada       |         | y   |
| --- | --- | --- | --------------- | --- | -------- | --- | --------- | ------------ | --------------- | ------- | --- |
|     |     |     |                 |     |          |     | ci¾n      | al esfuerzo. | recomendaciones |         |     |
|     |     |     |                 |     |          |     |           |              | para            | trabajo |     |
futuro.
Diagramas y do- Documentaci¾n Diagramas bßsi- Documentaci¾n Documentaci¾n
cumentaci¾n incompleta, in- cos presentes pe- clara, completa de calidad profe-
consistente o sin ro sin suficiente y con todos sionalcondiagra-
|     |     |     | diagramas. |     | detalle tÚcnico. |     | los         | diagramas | mas | detallados |     |
| --- | --- | --- | ---------- | --- | ---------------- | --- | ----------- | --------- | --- | ---------- | --- |
|     |     |     |            |     |                  |     | requeridos. |           | y   | README     |     |
reproducible.
Presentaci¾n No comunica Presentaci¾n Presentaci¾n cla- Presentaci¾npro-
oral adecuadamente parcialmente ra, tÚcnicamente fesional, dominio
|     |     |     | los | resultados; | estructurada; |     | correcta | y con | total | de la | so- |
| --- | --- | --- | --- | ----------- | ------------- | --- | -------- | ----- | ----- | ----- | --- |
no responde dificultad para evidenciaenvivo. luci¾n,respuestas
|     |             |                | preguntas. |                    | responder        | pre- |        |      | precisas  | y funda- |     |
| --- | ----------- | -------------- | ---------- | ------------------ | ---------------- | ---- | ------ | ---- | --------- | -------- | --- |
|     |             |                |            |                    | guntas tÚcnicas. |      |        |      | mentadas. |          |     |
| 12. | Ponderaci¾n |                |            |                    |                  |      |        |      |           |          |     |
|     |             | Criterio       |            |                    |                  | Peso | Puntos | mßx. |           |          |     |
|     |             | Diagn¾stico    |            | del problema       |                  | 10%  |        | 4    |           |          |     |
|     |             | Implementaci¾n |            | de                 | Redis            | 20%  |        | 4    |           |          |     |
|     |             | Observabilidad |            | y                  | mÚtricas         | 15%  |        | 4    |           |          |     |
|     |             | Pruebas        |            | de carga           | (Locust)         | 10%  |        | 4    |           |          |     |
|     |             | MÚtricas       |            | comparativas       |                  | 10%  |        | 4    |           |          |     |
|     |             | Justificaci¾n  |            | econ¾mica          |                  | 10%  |        | 4    |           |          |     |
|     |             | Evaluaci¾n     |            | esfuerzoûbeneficio |                  | 5%   |        | 4    |           |          |     |
|     |             | Diagramas      |            | y documentaci¾n    |                  | 10%  |        | 4    |           |          |     |
|     |             | Presentaci¾n   |            | oral               |                  | 10%  |        | 4    |           |          |     |
|     |             | Total          |            |                    |                  | 100% |        | ù    |           |          |     |
|     |             |                |            |                    |                  |      |        |      |           | Pßgina   | 11  |

| Hito 3 | ù SkyConnect |     | Airlines          |     |     | IngenierÝa | de Software |
| ------ | ------------ | --- | ----------------- | --- | --- | ---------- | ----------- |
| 13.    | Criterio     |     | de Funcionamiento |     |     |            |             |
El hito se considerarß aprobado cuando se cumplan todos los siguientes requisitos:
El sistema corre completamente con docker compose up sin errores manuales.
Existe una reducci¾n medible y documentada de la latencia en el endpoint GET
/flights.
Redis estß efectivamente integrado y el Cache Hit Ratio supera el 70% durante las
| pruebas |     | de carga. |     |     |     |     |     |
| ------- | --- | --------- | --- | --- | --- | --- | --- |
Los dashboards de Grafana muestran mÚtricas en tiempo real durante la presenta-
ci¾n.
Las mejoras estßn respaldadas por evidencia cuantitativa (CSV de Locust + captu-
| ras | de  | Grafana). |     |     |     |     |     |
| --- | --- | --------- | --- | --- | --- | --- | --- |
Se presenta una justificaci¾n econ¾mica con valores estimados fundamentados.
La documentaci¾n y el repositorio son suficientemente claros para que otro equipo
| reproduzca |                 | el  | entorno. |        |                 |           |     |
| ---------- | --------------- | --- | -------- | ------ | --------------- | --------- | --- |
| 14.        | Consideraciones |     |          | ╔ticas | y de Integridad | AcadÚmica |     |
Todoelc¾digodebeserdesarrolladoporelequipo.Elusodeherramientasdeasisten-
cia de IA (p.ej., GitHub Copilot, ChatGPT) estß permitido, pero debe declararse
en el informe especificando quÚ partes fueron asistidas y c¾mo fueron revisadas.
Los resultados de las pruebas de carga no pueden ser fabricados o editados manual-
mente.
Los integrantes del equipo deben ser capaces de explicar cualquier parte del c¾digo
| durante |     | la presentaci¾n. |     |     |     |     |     |
| ------- | --- | ---------------- | --- | --- | --- | --- | --- |
La detecci¾n de plagio o datos fabricados implica calificaci¾n inmediata con nota 1
| en  | el hito.  |     |            |     |     |     |     |
| --- | --------- | --- | ---------- | --- | --- | --- | --- |
| 15. | Preguntas |     | Frecuentes |     |     |     |     |
┐Puedo cambiar el stack del frontend? No es obligatorio ni recomendado; el foco
| estß | en  | el backend | y la | capa de cachÚ. |     |     |     |
| ---- | --- | ---------- | ---- | -------------- | --- | --- | --- |
┐Puedo agregar mßs endpoints? SÝ, pero los criterios de evaluaci¾n se centran en
| optimizar |     | GET | /flights. | Otros endpoints | son opcionales. |     |     |
| --------- | --- | --- | --------- | --------------- | --------------- | --- | --- |
┐QuÚ pasa si Redis no mejora la latencia? Es un resultado vßlido si estß bien do-
cumentado y analizado. Lo importante es la rigurosidad del proceso, no solo el
| resultado |     | positivo. |     |     |     |     |     |
| --------- | --- | --------- | --- | --- | --- | --- | --- |
Pßgina 12

| Hito 3 | ù SkyConnect | Airlines |     | IngenierÝa | de Software |
| ------ | ------------ | -------- | --- | ---------- | ----------- |
┐El TTL de Redis es fijo? No. El equipo debe justificar el TTL escogido seg·n la vo-
| latilidad | del | dato y el | impacto en la consistencia. |     |     |
| --------- | --- | --------- | --------------------------- | --- | --- |
┐Debo implementar autenticaci¾n? No. El sistema base no incluye autenticaci¾n y
| no  | es requerida | para este | hito. |     |     |
| --- | ------------ | --------- | ----- | --- | --- |
Pßgina 13
