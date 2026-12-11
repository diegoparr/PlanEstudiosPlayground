# Plan de estudios · Playground

Este repositorio reúne implementaciones, laboratorios y evidencias prácticas de la ruta de Ciencias de la Computación y AI Engineering. El roadmap está organizado en 15 semanas: ocho de fundamentos y preparación para empleabilidad, seguidas de siete de profundización en sistemas e infraestructura.

## Estructura actual

```text
.
├── sem-1/
│   ├── arraylist.py
│   └── hash-table.py
└── README.md
```

- `sem-1/arraylist.py`: experimento sobre el crecimiento de capacidad de una lista de Python.
- `sem-1/hash-table.py`: borrador de tabla hash; se completará y probará durante la Semana 1.

## Hoja de ruta de actividades

Las casillas marcan trabajo futuro. Guarda las implementaciones, pruebas, laboratorios y notas en las carpetas correspondientes; registra enlaces o conclusiones en una nota semanal.

### Fase 1 · Vacaciones: fundamentos y empleabilidad

#### Semana 1 · Complejidad, tablas hash y estructuras lineales
- [ ] Estudiar Big-O, arreglos, listas enlazadas, tablas hash, colisiones, factor de carga, redimensionamiento, pilas y colas.
- [ ] Completar una tabla hash en Python con encadenamiento separado y pruebas con `pytest`; ampliar los experimentos de arreglos/listas.
- [ ] Resolver 6–8 problemas de Arrays & Hashing / Two Pointers; practicar SQL básico y un ejercicio cronometrado breve.

#### Semana 2 · Árboles, heaps y grafos
- [ ] Repasar patrones de búsqueda, ventana deslizante, árboles, BST, heaps, tries y grafos.
- [ ] Implementar un BST, un min-heap y recorridos BFS/DFS sobre un grafo.
- [ ] Resolver 6–8 problemas de Sliding Window, Stack y Binary Search; diseñar un acortador de URLs.

#### Semana 3 · Almacenamiento, índices y B+ Trees
- [ ] Estudiar páginas de disco, I/O, B+ Trees e índices.
- [ ] En PostgreSQL, cargar 500.000 filas, comparar planes con `EXPLAIN ANALYZE` y probar búsqueda vectorial con `pgvector`.
- [ ] Resolver 6–8 problemas de Linked List y Trees; practicar CTEs y funciones de ventana en SQL.

#### Semana 4 · Transacciones, concurrencia y ACID
- [ ] Estudiar WAL, MVCC, niveles de aislamiento y anomalías de concurrencia.
- [ ] Reproducir lecturas no repetibles, write skew, errores de serialización con reintento y un deadlock en PostgreSQL.
- [ ] Resolver 6–8 problemas de Trees, Heaps y Tries; estudiar replicación y particionamiento.

#### Semana 5 · Diseño, SOLID y estrategia de pruebas
- [ ] Estudiar SOLID, inyección de dependencias, Strategy, Factory, Adapter y test doubles.
- [ ] Escribir un ADR, refactorizar un módulo acoplado de un proyecto y cubrirlo con pruebas unitarias usando stubs/mocks.
- [ ] Resolver 6–8 problemas de Graphs (BFS/DFS); diseñar el uso de balanceadores, CDN y rate limiting.

#### Semana 6 · AI Engineering I: evals y observabilidad de LLMs
- [ ] Estudiar evaluaciones deterministas, LLM-as-a-judge y análisis de errores en pipelines RAG/agentes.
- [ ] Construir un harness Python de 30–50 casos sintéticos para el pipeline de auditoría: validación JSON, juez, latencia/costo por token y ejecución en CI.
- [ ] Resolver 6 problemas de Backtracking y Graphs y hacer dos sesiones cronometradas.

#### Semana 7 · AI Engineering II: agentes, MCP y seguridad
- [ ] Estudiar MCP, permisos mínimos y prompt injection indirecta.
- [ ] Crear un servidor MCP de solo lectura en TypeScript; probarlo con MCP Inspector y evaluar selección de herramientas y defensas.
- [ ] Resolver 6 problemas de 1-D DP e Intervals y hacer dos sesiones cronometradas.

#### Semana 8 · Resiliencia y capstone de System Design con IA
- [ ] Estudiar backoff con jitter, idempotencia, token bucket, circuit breaker y CAP.
- [ ] Construir un servicio NestJS con endpoint RAG, caché, rate limiting, reintentos, idempotencia y circuit breaker; dockerizarlo y documentarlo con ADR y diagrama.
- [ ] Repasar problemas fallados y realizar tres simulacros en inglés: algoritmos, system design RAG y entrevista conductual STAR.

### Fase 2 · Post-vacaciones: profundización en CS e infraestructura

#### Semana 9 · Sistemas operativos, concurrencia y runtime
- [ ] Estudiar procesos, hilos, context switch, mutex, semáforos y canales.
- [ ] Investigar memoria virtual, page faults, swap, heap, garbage collection y fugas de recursos.
- [ ] Provocar un deadlock, implementar un pool de workers y resolver carreras bajo contención.

#### Semana 10 · Redes y protocolos modernos
- [ ] Estudiar TCP/IP, direccionamiento, TCP, UDP, DNS, congestión y backpressure.
- [ ] Comparar HTTP/2, HTTP/3/QUIC, gRPC y WebSockets.
- [ ] Inspeccionar TCP/DNS y emular latencia, pérdida y jitter; registrar métricas.

#### Semana 11 · Rendimiento y operación de sistemas
- [ ] Aprender a leer heap dumps, perfiles de CPU y flame graphs.
- [ ] Localizar fugas, bloqueos y agotamiento de file descriptors en Linux.
- [ ] Reproducir una latencia de 3 segundos e identificar su causa con trazas y perfiles.

#### Semana 12 · Observabilidad y diagnóstico
- [ ] Instrumentar una petición con OpenTelemetry, métricas Prometheus y logs estructurados correlacionados.
- [ ] Definir métricas de salud, alertas accionables y un runbook de respuesta.
- [ ] Aislar una regresión de rendimiento usando trazas y perfiles.

#### Semana 13 · Fundamentos de ML y matemáticas discretas
- [ ] Estudiar regresión, clasificación y descenso de gradiente.
- [ ] Practicar espacios vectoriales, similitud coseno y chunking para recuperación RAG.
- [ ] Calcular Precision, Recall, F1 y matriz de confusión sobre un dataset.
- [ ] Repasar lógica, conjuntos, cuantificadores y relaciones.
- [ ] Resolver ejercicios de inducción, recurrencias, combinatoria y probabilidad.
- [ ] Justificar la corrección y complejidad de tres algoritmos con invariantes y casos límite.

#### Semana 14 · Seguridad aplicada e identidad
- [ ] Repasar hashes criptográficos, cifrado, firmas, TLS y errores comunes.
- [ ] Implementar autenticación/autorización con OAuth2/OIDC, scopes, rotación de tokens y gestión segura de secretos.
- [ ] Crear un modelo STRIDE, priorizar riesgos y definir controles, alertas y recuperación.

#### Semana 15 · Cloud, DevOps y operación avanzada
- [ ] Estudiar imágenes y contenedores, orquestación, infraestructura declarativa, backups, RPO y RTO.
- [ ] Empaquetar una API con Docker y practicar deployments, servicios, health checks y configuración de Kubernetes.
- [ ] Definir infraestructura reproducible con Terraform y practicar configuración segura y recuperación.

## Ejecutar los ejercicios actuales

Desde la carpeta raíz, con Python instalado:

```powershell
python .\sem-1\arraylist.py
python .\sem-1\hash-table.py
```

El experimento de `arraylist.py` usa valores de tamaño propios de una instalación de CPython; la capacidad que imprime es una estimación y puede variar según la versión y plataforma.

## Registrar avances semanales

Guarda apuntes y evidencias junto a los ejercicios, por ejemplo en `sem-1/semana-01.md`:

```markdown
# Semana 1 · Complejidad, tablas hash y estructuras lineales

## Avances y evidencias
- Qué implementé o practiqué:
- Enlaces a código, ejercicios o apuntes:
- Qué aprendí:

## Dificultades y preguntas
-

## Próximos pasos
-

## Tiempo dedicado
-
```

Actualiza las actividades de este roadmap conforme avances y enlaza desde la nota semanal los archivos, pruebas o proyectos relacionados.
