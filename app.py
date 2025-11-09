# app.py - Versión final completa
def leer_ventas():
    return [120.0, 50.5, 300.0, 89.9, 40.0]

def validar_montos(montos):
    validados = []
    for i, m in enumerate(montos):
        try:
            valor = float(m)
            if valor < 0:
                print(f"[AVISO] Monto negativo en posición {i}: {m} -> 0")
                valor = 0.0
            validados.append(valor)
        except Exception:
            print(f"[AVISO] Monto inválido en posición {i}: {m} -> 0")
            validados.append(0.0)
    return validados

def generar_reporte(montos):
    if not montos:
        return {"total": 0, "cantidad": 0, "promedio": 0, "max": 0, "min": 0}
    
    total = sum(montos)
    cantidad = len(montos)
    promedio = total / cantidad
    
    return {
        "total": round(total, 2),
        "cantidad": cantidad,
        "promedio": round(promedio, 2),
        "max": max(montos),
        "min": min(montos)
    }

if __name__ == "__main__":
    ventas = leer_ventas()
    ventas = validar_montos(ventas)
    reporte = generar_reporte(ventas)
    print("REPORTE:", reporte)