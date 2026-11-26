import os, sys, subprocess, time
from urllib.parse import urlparse
import pgserver, psycopg
S = os.path.dirname(os.path.abspath(__file__))
srv = pgserver.get_server(os.path.join(S, "pgdata"), cleanup_mode="stop")
u = urlparse(srv.get_uri())
env = dict(os.environ, PGU=u.username or "postgres", PGP=u.password or "", PGH=u.hostname or "127.0.0.1",
           PGPORT_T=str(u.port or 5432), DB_ENGINE="sqlite", DJANGO_SECRET_KEY="clave-solo-para-pruebas-locales",
           DJANGO_DEBUG="True", DJANGO_ALLOWED_HOSTS="localhost,testserver,127.0.0.1",
           DJANGO_SETTINGS_MODULE="settings_prueba", PYTHONIOENCODING="utf-8")
repo = os.path.join(S, "epyc_repo")
def correr(titulo, args):
    print("\n#####", titulo, "\n$", " ".join(args[1:]), flush=True)
    r = subprocess.run(args, cwd=repo, env=env, capture_output=True, encoding="utf-8", errors="replace")
    print(r.stdout); print(r.stderr); print("exit", r.returncode, flush=True)
with psycopg.connect(srv.get_uri()) as c:
    print("PostgreSQL:", c.execute("select version()").fetchone()[0])
py = sys.executable
print(time.strftime("%d-%m-%Y %H:%M"))
correr("CONCURRENCIA (5 repeticiones)" , [py, "manage.py", "test", "Inventario.tests.ConcurrenciaTests", "-v", "2", "--noinput"])
for i in range(2, 6):
    correr(f"repetición {i}", [py, "manage.py", "test", "Inventario.tests.ConcurrenciaTests", "--noinput"])
correr("ARCHIVOS ESTATICOS", [py, "manage.py", "collectstatic", "--noinput", "-v", "0"])
correr("SUITE COMPLETA en PostgreSQL", [py, "-m", "coverage", "run", "--source=Inventario,gestion,Epyc", "manage.py", "test", "--noinput"])
correr("COBERTURA", [py, "-m", "coverage", "report"])
srv.cleanup()
