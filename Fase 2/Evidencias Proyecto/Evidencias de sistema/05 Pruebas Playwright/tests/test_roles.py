"""Roles: una cuenta de cliente autenticada queda fuera del panel administrativo."""
import re
from playwright.sync_api import expect
from conftest import BASE, SUFIJO, rut_con_dv

RUTAS = ["/gestion/", "/gestion/inventario/", "/gestion/clientes/", "/gestion/cotizaciones/",
         "/gestion/reservas/", "/gestion/preparacion/", "/gestion/despachos/",
         "/gestion/devoluciones/", "/gestion/mermas/", "/gestion/calendario/",
         "/gestion/reportes/", "/gestion/usuarios/", "/gestion/configuracion/"]


def _rotulo(page, texto):
    """Franja visible en el video para saber qué se está comprobando."""
    page.evaluate("""t => { const d = document.createElement('div'); d.textContent = t;
        d.style.cssText = 'position:fixed;left:0;right:0;bottom:0;z-index:999999;background:#111;color:#fff;' +
        'font:600 16px sans-serif;padding:12px 18px;text-align:center'; document.body.appendChild(d); }""", texto)


def test_G35_cliente_autenticado_no_entra_al_panel(pagina, evidencia):
    p = pagina
    clave = "Prueba-Cliente-2026!"
    # 1. Crear la cuenta de cliente y quedar con la sesión iniciada
    p.goto(BASE + "/cuenta/registro/")
    p.fill("input[name=nombre]", f"PRUEBA Rol Cliente {SUFIJO}")
    p.fill("input[name=rut]", rut_con_dv(15000000 + int(SUFIJO[-6:])))
    p.fill("input[name=telefono]", "+56 9 3333 4444")
    p.fill("input[name=email]", f"prueba.rol.{SUFIJO}@example.com")
    p.fill("input[name=password]", clave)
    p.fill("input[name=password2]", clave)
    p.get_by_role("button", name="Crear cuenta").click()
    p.wait_for_url(re.compile(r"/cuenta/?$"), timeout=60000)
    _rotulo(p, "1. Cliente autenticado: puede ver «Mi cuenta» (/cuenta/)")
    p.wait_for_timeout(1500)
    evidencia(p, "cliente_con_sesion_en_mi_cuenta")

    # 2. Con la misma sesión, intentar cada módulo del panel
    for n, ruta in enumerate(RUTAS, start=1):
        p.goto(BASE + ruta)
        expect(p).to_have_url(re.compile(r"/gestion/login/"))
        expect(p.locator("body")).not_to_contain_text("Resumen general")
        expect(p.locator("#login-clave")).to_be_visible()
        _rotulo(p, f"2. Cliente autenticado intentó abrir {ruta} → enviado al login del panel ({n}/{len(RUTAS)})")
        p.wait_for_timeout(700)
        if ruta in ("/gestion/", "/gestion/usuarios/", "/gestion/configuracion/"):
            evidencia(p, "rechazado_" + ruta.strip("/").replace("/", "_"))

    # 3. La sesión de cliente sigue activa: el rechazo no se debe a haberla perdido
    p.goto(BASE + "/cuenta/")
    expect(p).to_have_url(re.compile(r"/cuenta/?$"))
    _rotulo(p, "3. La sesión de cliente sigue activa después de los 13 intentos")
    p.wait_for_timeout(1500)
    evidencia(p, "sesion_de_cliente_sigue_activa")
