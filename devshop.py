# devshop.py
# DevShop v0.1 — Gestion de productos desde consola
# Modulo 1, Sesion 01 — Variables, tipos y E/S
# Autor: ___________________ | Fecha: ___________

# ── Constante global ─────────────────────────────
MONEDA = "COP"

# ── Datos del producto (hardcodeado en S01) ──────
nombre_producto = "Laptop Lenovo IdeaPad"
precio_producto = 2_500_000    # int
stock_producto  = 10           # int
disponible      = True         # bool

def mostrar_producto() -> None:
    """Muestra en consola los datos del producto."""
    linea  = "─" * 35
    estado = "Disponible" if disponible else "Agotado"

    print(f"\n{linea}")
    print(f"  {'DETALLE DEL PRODUCTO':^31}")
    print(f"{linea}")
    print(f"  Nombre : {nombre_producto}")
    print(f"  Precio : ${precio_producto:,} {MONEDA}")
    print(f"  Stock  : {stock_producto} unidades")
    print(f"  Estado : {estado}")
    print(f"{linea}")

def menu() -> None:
    """Bucle principal de la aplicacion."""
    while True:
        print("\n╔══════════════════════════╗")
        print("║     DevShop v0.1         ║")
        print("╠══════════════════════════╣")
        print("║  1. Ver producto         ║")
        print("║  0. Salir                ║")
        print("╚══════════════════════════╝")

        opcion = input("  Seleccione: ").strip()

        if opcion == "1":
            mostrar_producto()
        elif opcion == "0":
            print("\n  Hasta luego!")
            break
        else:
            print(f"  Opcion '{opcion}' no valida.")

# ── Punto de entrada ─────────────────────
if __name__ == "__main__":
    menu()
