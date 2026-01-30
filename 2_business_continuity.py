"""
Priorización de Procesos según Impacto y RTO
Business Continuity Management - Práctica Académica
Universidad Mariano Gálvez de Guatemala
Curso: Planificación para la Continuidad del Negocio
"""

import pandas as pd
from datetime import datetime

print("""
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║        PRIORIZACIÓN DE PROCESOS CRÍTICOS - TECHSECURE SOLUTIONS      ║
║                Universidad Mariano Gálvez de Guatemala               ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
""")

procesos = [
    {
        "Proceso": "Operación SOC 24/7",
        "Impacto": 5,
        "RTO": 2,
        "RPO": 0,
        "Descripcion": "Centro de Operaciones de Seguridad"
    },
    {
        "Proceso": "Atención a Clientes (Tickets)",
        "Impacto": 4,
        "RTO": 4,
        "RPO": 1,
        "Descripcion": "Sistema de gestión de tickets y soporte"
    },
    {
        "Proceso": "Facturación y Cobranza",
        "Impacto": 4,
        "RTO": 8,
        "RPO": 4,
        "Descripcion": "Generación de facturas y cobros"
    },
    {
        "Proceso": "Respuesta a Incidentes",
        "Impacto": 5,
        "RTO": 1,
        "RPO": 0,
        "Descripcion": "Equipo de respuesta a incidentes de seguridad"
    },
    {
        "Proceso": "Monitoreo de Infraestructura",
        "Impacto": 4,
        "RTO": 3,
        "RPO": 0.5,
        "Descripcion": "SIEM y herramientas de monitoreo"
    },
    {
        "Proceso": "Gestión de Vulnerabilidades",
        "Impacto": 3,
        "RTO": 24,
        "RPO": 8,
        "Descripcion": "Escaneo y gestión de vulnerabilidades"
    },
    {
        "Proceso": "Recursos Humanos",
        "Impacto": 2,
        "RTO": 48,
        "RPO": 24,
        "Descripcion": "Nómina, contratación, capacitación"
    },
    {
        "Proceso": "Marketing y Comunicaciones",
        "Impacto": 2,
        "RTO": 72,
        "RPO": 48,
        "Descripcion": "Campañas y comunicación corporativa"
    },
    {
        "Proceso": "Investigación y Desarrollo",
        "Impacto": 3,
        "RTO": 48,
        "RPO": 24,
        "Descripcion": "Desarrollo de nuevas soluciones"
    },
    {
        "Proceso": "Gestión de Cumplimiento",
        "Impacto": 4,
        "RTO": 12,
        "RPO": 8,
        "Descripcion": "Auditorías, ISO, regulaciones"
    }
]

print("\n" + "="*70)
print(" ANÁLISIS DE PROCESOS CRÍTICOS")
print("="*70 + "\n")

df = pd.DataFrame(procesos)

df["Impacto_Normalizado"] = df["Impacto"] / df["Impacto"].max()
df["RTO_Normalizado"] = (1 - (df["RTO"] / df["RTO"].max()))
df["Prioridad_Score"] = (df["Impacto_Normalizado"] * 0.7) + (df["RTO_Normalizado"] * 0.3)

def clasificar_criticidad(score):
    if score >= 0.80:
        return "CRÍTICO"
    elif score >= 0.60:
        return "ALTO"
    elif score >= 0.40:
        return "MEDIO"
    else:
        return "BAJO"

df["Criticidad"] = df["Prioridad_Score"].apply(clasificar_criticidad)
df_ordenado = df.sort_values(by="Prioridad_Score", ascending=False)

print("📊 TABLA DE PRIORIZACIÓN DE PROCESOS:")
print("-"*70)
print(df_ordenado[["Proceso", "Impacto", "RTO", "Prioridad_Score", "Criticidad"]].to_string(index=False))

print("\n" + "="*70)
print(" ANÁLISIS POR NIVEL DE CRITICIDAD")
print("="*70 + "\n")

criticidad_counts = df_ordenado["Criticidad"].value_counts()

print("🔴 PROCESOS CRÍTICOS:", criticidad_counts.get("CRÍTICO", 0))
criticos = df_ordenado[df_ordenado["Criticidad"] == "CRÍTICO"]
for _, row in criticos.iterrows():
    print(f"   • {row['Proceso']} (RTO: {row['RTO']}h, Impacto: {row['Impacto']}/5)")

print(f"\n🟠 PROCESOS ALTO:", criticidad_counts.get("ALTO", 0))
altos = df_ordenado[df_ordenado["Criticidad"] == "ALTO"]
for _, row in altos.iterrows():
    print(f"   • {row['Proceso']} (RTO: {row['RTO']}h, Impacto: {row['Impacto']}/5)")

print(f"\n🟡 PROCESOS MEDIO:", criticidad_counts.get("MEDIO", 0))
medios = df_ordenado[df_ordenado["Criticidad"] == "MEDIO"]
for _, row in medios.iterrows():
    print(f"   • {row['Proceso']} (RTO: {row['RTO']}h, Impacto: {row['Impacto']}/5)")

print(f"\n🟢 PROCESOS BAJO:", criticidad_counts.get("BAJO", 0))
bajos = df_ordenado[df_ordenado["Criticidad"] == "BAJO"]
for _, row in bajos.iterrows():
    print(f"   • {row['Proceso']} (RTO: {row['RTO']}h, Impacto: {row['Impacto']}/5)")

print("\n" + "="*70)
print(" RECOMENDACIONES PARA BUSINESS CONTINUITY PLAN")
print("="*70 + "\n")

print("📋 ESTRATEGIAS SUGERIDAS POR PROCESO:\n")

for _, row in df_ordenado.iterrows():
    print(f"▸ {row['Proceso']}")
    print(f"  Criticidad: {row['Criticidad']} | RTO: {row['RTO']}h | RPO: {row['RPO']}h")
    
    if row['Criticidad'] == "CRÍTICO":
        print(f"  ✓ Estrategia: Redundancia activa / Hot site")
        print(f"  ✓ Inversión: Alta prioridad")
        print(f"  ✓ Pruebas: Mensuales")
    elif row['Criticidad'] == "ALTO":
        print(f"  ✓ Estrategia: Warm site / Backup automatizado")
        print(f"  ✓ Inversión: Prioridad media-alta")
        print(f"  ✓ Pruebas: Trimestrales")
    elif row['Criticidad'] == "MEDIO":
        print(f"  ✓ Estrategia: Cold site / Respaldo diario")
        print(f"  ✓ Inversión: Prioridad media")
        print(f"  ✓ Pruebas: Semestrales")
    else:
        print(f"  ✓ Estrategia: Procedimientos manuales / Backup semanal")
        print(f"  ✓ Inversión: Bajo")
        print(f"  ✓ Pruebas: Anuales")
    
    print()

archivo_csv = "priorizacion_procesos.csv"
df_ordenado.to_csv(archivo_csv, index=False)

print("="*70)
print(f"✅ Resultados guardados en: {archivo_csv}")
print(f"📅 Fecha de análisis: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("="*70 + "\n")

print("📊 RESUMEN EJECUTIVO - BUSINESS IMPACT ANALYSIS:\n")

total_procesos = len(df_ordenado)
criticos_count = len(df_ordenado[df_ordenado["Criticidad"] == "CRÍTICO"])
altos_count = len(df_ordenado[df_ordenado["Criticidad"] == "ALTO"])

print(f"• Total de procesos analizados: {total_procesos}")
print(f"• Procesos críticos (requieren atención inmediata): {criticos_count} ({criticos_count/total_procesos*100:.1f}%)")
print(f"• Procesos de alto impacto: {altos_count} ({altos_count/total_procesos*100:.1f}%)")
print(f"• RTO promedio de procesos críticos: {df_ordenado[df_ordenado['Criticidad']=='CRÍTICO']['RTO'].mean():.1f} horas")
print(f"• RPO promedio de procesos críticos: {df_ordenado[df_ordenado['Criticidad']=='CRÍTICO']['RPO'].mean():.1f} horas")

print("\n💡 CONCLUSIÓN:")
print(f"   TechSecure Solutions debe priorizar la continuidad de {criticos_count} procesos")
print("   críticos que representan el core business y requieren capacidades de")
print("   recuperación en menos de 4 horas.")

print("\n" + "="*70)
print(" Análisis completado exitosamente")
print("="*70)