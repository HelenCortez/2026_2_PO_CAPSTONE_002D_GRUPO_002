# Pruebas automáticas de la versión actual (27-11-2026)

- Código: Benjamin-Romero-Cortes/Epyc, commit 29dcfe3.
- Base: PostgreSQL 16.2 temporal y local (producción usa PostgreSQL 17); no se tocaron datos reales.
- Suite completa: 175 de 175 aprobadas, sin omisiones.
- Reservas simultáneas (`test_confirmaciones_simultaneas`): aprobada 5 de 5 veces por separado.
- En SQLite esa prueba se salta automáticamente (174 aprobadas y 1 omitida); la cobertura de 86 % se midió en esa ejecución.

Salida completa en `salida_postgresql_version_actual.txt`.

## Repetirla
1. Clonar el repositorio en `epyc_repo` y dejar `correr_pruebas_postgresql.py` al lado de esa carpeta.
2. Copiar `settings_prueba.py` en la raíz de `epyc_repo`.
3. `pip install -r epyc_repo/requirements.txt pgserver` (Python 3.12).
4. `python correr_pruebas_postgresql.py` (genera `salida_pg_actual.txt`).
