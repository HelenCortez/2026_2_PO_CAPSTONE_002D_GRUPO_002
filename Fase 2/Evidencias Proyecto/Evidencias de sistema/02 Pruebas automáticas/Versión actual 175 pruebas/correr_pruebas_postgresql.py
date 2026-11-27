import os, sys, subprocess, time, re
from urllib.parse import urlparse
import pgserver, psycopg
S = os.path.dirname(os.path.abspath(__file__)); repo = os.path.join(S, "epyc_repo")
srv = pgserver.get_server(os.path.join(S, "pgdata"), cleanup_mode="stop"); u = urlparse(srv.get_uri())
env = dict(os.environ, PGU=u.username or "postgres", PGP=u.password or "", PGH=u.hostname or "127.0.0.1", PGPORT_T=str(u.port or 5432),
           DB_ENGINE="sqlite", DJANGO_SECRET_KEY="solo-pruebas", DJANGO_DEBUG="True", DJANGO_ALLOWED_HOSTS="localhost,testserver,127.0.0.1",
           DJANGO_SETTINGS_MODULE="settings_prueba", PYTHONIOENCODING="utf-8")
sal = []
with psycopg.connect(srv.get_uri()) as c: sal.append("PostgreSQL: " + c.execute("select version()").fetchone()[0])
sal.append("Commit: " + subprocess.run(["git", "-C", repo, "log", "-1", "--format=%h %s"], capture_output=True, encoding="utf-8").stdout.strip())
sal.append("Fecha: " + time.strftime("%d-%m-%Y %H:%M"))
def correr(titulo, args):
    r = subprocess.run([sys.executable, *args], cwd=repo, env=env, capture_output=True, encoding="utf-8", errors="replace")
    sal.append(f"\n##### {titulo}\n$ python {' '.join(args)}\n{r.stdout}\n{r.stderr}\nexit {r.returncode}")
    res = re.findall(r"^(Ran .*|OK.*|FAILED.*)$", r.stderr, re.M); print(titulo, r.returncode, res)
correr("ARCHIVOS ESTATICOS", ["manage.py", "collectstatic", "--noinput", "-v", "0"])
for i in range(1, 6): correr(f"CONCURRENCIA {i} de 5", ["manage.py", "test", "Inventario.tests.ConcurrenciaTests", "-v", "2", "--noinput"])
correr("SUITE COMPLETA", ["manage.py", "test", "-v", "2", "--noinput"])
t = "\n".join(sal)
t = re.sub(r"[A-Za-z]:.{0,3}Users.{0,3}hcort[^\"\n]*?(pgvenv|epyc_repo)", r"<carpeta_temporal>/\1", t).replace("hcort", "usuario")
open(os.path.join(S, "salida_pg_actual.txt"), "w", encoding="utf-8").write(t)
srv.cleanup()
