# Prueba de confirmaciones simultáneas en PostgreSQL (26-11-2026)

- Código: repositorio Benjamin-Romero-Cortes/Epyc, commit 457425e.
- Base: PostgreSQL 16.2 temporal en un equipo local (paquete `pgserver`). Producción usa PostgreSQL 17 en Supabase; no se tocó.
- Prueba: `Inventario.tests.ConcurrenciaTests.test_confirmaciones_simultaneas` (stock 100, dos solicitudes de 60 para la misma fecha, dos hilos a la vez).
- Resultado: aprobada en 5 de 5 ejecuciones. Suite completa: 160 de 160, sin omisiones.
- Alcance: prueba la función de confirmación del servidor; no simula dos navegadores contra el sistema publicado.
- La cobertura del 86 % corresponde a la ejecución local documentada antes; no se volvió a informar aquí.

## Repetirla
1. Clonar el repositorio en `epyc_repo` y copiar `settings_prueba.py` en su raíz; dejar `correr_pg.py` al lado de esa carpeta.
2. `pip install -r epyc_repo/requirements.txt pgserver coverage` (Python 3.12).
3. Si PostgreSQL indica `invalid value for parameter "TimeZone"`, copiar `tzdata/zoneinfo` en `pgserver/pginstall/share/postgresql/timezone`.
4. `python correr_pg.py`

Salida completa en `salida_postgresql.txt`.
