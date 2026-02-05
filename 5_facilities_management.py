#!/usr/bin/env python3
"""
Dashboard de Monitoreo de Instalaciones
Facilities Management - Práctica Académica
Universidad Mariano Gálvez de Guatemala
Curso: Planificación para la Continuidad del Negocio
"""

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px
from datetime import datetime
import json
import random

print("""
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║    DASHBOARD DE FACILITIES MANAGEMENT - TECHSECURE SOLUTIONS         ║
║                Universidad Mariano Gálvez de Guatemala               ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
""")

data_actual = {
    "Instalacion": [
        "Data Center Principal",
        "SOC 24/7",
        "Oficinas Administrativas",
        "Sala de Servidores Backup",
        "Área de Desarrollo"
    ],
    "Temperatura (°C)": [22.5, 23.1, 24.8, 21.9, 25.2],
    "Humedad (%)": [45, 48, 55, 42, 58],
    "Consumo Energía (kWh)": [2800, 450, 320, 1200, 180],
    "Nivel Ocupación (%)": [90, 100, 65, 75, 45],
    "Alertas Activas": [1, 0, 0, 2, 0],
    "Estado UPS": ["OK", "OK", "OK", "ADVERTENCIA", "OK"],
    "Aire Acondicionado": ["OPERATIVO", "OPERATIVO", "OPERATIVO", "OPERATIVO", "MANTENIMIENTO"]
}

df = pd.DataFrame(data_actual)

horas = list(range(24))
temperatura_dc = [22 + random.uniform(-1, 1) for _ in range(24)]
temperatura_soc = [23 + random.uniform(-0.8, 0.8) for _ in range(24)]
temperatura_oficinas = [24 + random.uniform(-1.5, 1.5) for _ in range(24)]

df_historico = pd.DataFrame({
    'Hora': horas,
    'Data Center': temperatura_dc,
    'SOC 24/7': temperatura_soc,
    'Oficinas': temperatura_oficinas
})

mantenimiento = {
    "Equipo": [
        "UPS Data Center Principal",
        "Sistema HVAC - DC",
        "Generador Eléctrico",
        "Sistema Detección Incendios",
        "Control de Acceso Biométrico",
        "Cámaras CCTV",
        "Aire Acondicionado - Oficinas",
        "Sistema de Iluminación de Emergencia"
    ],
    "Último Mantenimiento": [
        "2025-12-15", "2025-11-20", "2025-10-05", 
        "2026-01-10", "2025-12-01", "2025-11-15",
        "2026-01-20", "2025-09-30"
    ],
    "Próximo Mantenimiento": [
        "2026-03-15", "2026-02-20", "2026-01-05",
        "2026-04-10", "2026-03-01", "2026-02-15",
        "2026-04-20", "2025-12-30"
    ],
    "Estado": [
        "OK", "OK", "URGENTE", "OK", "OK", "OK", "OK", "VENCIDO"
    ]
}

df_mantenimiento = pd.DataFrame(mantenimiento)

hoy = datetime.now()
for idx, fecha in enumerate(df_mantenimiento['Próximo Mantenimiento']):
    fecha_obj = datetime.strptime(fecha, "%Y-%m-%d")
    dias = (fecha_obj - hoy).days
    
    if dias < 0:
        df_mantenimiento.at[idx, 'Estado'] = 'VENCIDO'
    elif dias <= 7:
        df_mantenimiento.at[idx, 'Estado'] = 'URGENTE'
    elif dias <= 30:
        df_mantenimiento.at[idx, 'Estado'] = 'PRÓXIMO'
    else:
        df_mantenimiento.at[idx, 'Estado'] = 'OK'

def crear_dashboard():
    """Genera dashboard interactivo con Plotly"""
    
    print("\n" + "="*70)
    print(" GENERANDO DASHBOARD DE FACILITIES MANAGEMENT")
    print("="*70 + "\n")
    
    # Crear figura con subplots
    fig = make_subplots(
        rows=3, cols=2,
        subplot_titles=(
            'Temperatura por Instalación',
            'Consumo Energético',
            'Nivel de Ocupación',
            'Alertas Activas',
            'Histórico de Temperatura (24h)',
            'Estado de Mantenimiento Preventivo'
        ),
        specs=[
            [{"type": "bar"}, {"type": "bar"}],
            [{"type": "bar"}, {"type": "bar"}],
            [{"type": "scatter"}, {"type": "table"}]
        ],
        vertical_spacing=0.12,
        horizontal_spacing=0.15
    )
    
    fig.add_trace(
        go.Bar(
            x=df["Instalacion"],
            y=df["Temperatura (°C)"],
            name="Temperatura",
            marker_color='lightblue',
            text=df["Temperatura (°C)"],
            textposition='auto',
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Bar(
            x=df["Instalacion"],
            y=df["Consumo Energía (kWh)"],
            name="Energía",
            marker_color='orange',
            text=df["Consumo Energía (kWh)"],
            textposition='auto',
        ),
        row=1, col=2
    )
    
    fig.add_trace(
        go.Bar(
            x=df["Instalacion"],
            y=df["Nivel Ocupación (%)"],
            name="Ocupación",
            marker_color='green',
            text=df["Nivel Ocupación (%)"],
            textposition='auto',
        ),
        row=2, col=1
    )
    
    colors = ['red' if x > 0 else 'lightgray' for x in df["Alertas Activas"]]
    fig.add_trace(
        go.Bar(
            x=df["Instalacion"],
            y=df["Alertas Activas"],
            name="Alertas",
            marker_color=colors,
            text=df["Alertas Activas"],
            textposition='auto',
        ),
        row=2, col=2
    )
    
    fig.add_trace(
        go.Scatter(
            x=df_historico['Hora'],
            y=df_historico['Data Center'],
            mode='lines+markers',
            name='Data Center',
            line=dict(color='blue', width=2)
        ),
        row=3, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=df_historico['Hora'],
            y=df_historico['SOC 24/7'],
            mode='lines+markers',
            name='SOC 24/7',
            line=dict(color='green', width=2)
        ),
        row=3, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=df_historico['Hora'],
            y=df_historico['Oficinas'],
            mode='lines+markers',
            name='Oficinas',
            line=dict(color='orange', width=2)
        ),
        row=3, col=1
    )
    
    cell_colors = []
    for estado in df_mantenimiento['Estado']:
        if estado == 'VENCIDO':
            cell_colors.append('lightcoral')
        elif estado == 'URGENTE':
            cell_colors.append('lightyellow')
        elif estado == 'PRÓXIMO':
            cell_colors.append('lightblue')
        else:
            cell_colors.append('lightgreen')
    
    fig.add_trace(
        go.Table(
            header=dict(
                values=['Equipo', 'Estado'],
                fill_color='steelblue',
                align='left',
                font=dict(color='white', size=12)
            ),
            cells=dict(
                values=[
                    df_mantenimiento['Equipo'],
                    df_mantenimiento['Estado']
                ],
                fill_color=[['white']*len(df_mantenimiento), cell_colors],
                align='left',
                font=dict(size=11)
            )
        ),
        row=3, col=2
    )
    
    fig.update_layout(
        title_text="Dashboard de Facilities Management - TechSecure Solutions",
        title_font_size=20,
        showlegend=False,
        height=1200,
        width=1400,
        font=dict(size=10)
    )
    
    fig.update_xaxes(title_text="", row=1, col=1, tickangle=-45)
    fig.update_xaxes(title_text="", row=1, col=2, tickangle=-45)
    fig.update_xaxes(title_text="", row=2, col=1, tickangle=-45)
    fig.update_xaxes(title_text="", row=2, col=2, tickangle=-45)
    fig.update_xaxes(title_text="Hora del día", row=3, col=1)
    
    fig.update_yaxes(title_text="°C", row=1, col=1)
    fig.update_yaxes(title_text="kWh", row=1, col=2)
    fig.update_yaxes(title_text="%", row=2, col=1)
    fig.update_yaxes(title_text="Cantidad", row=2, col=2)
    fig.update_yaxes(title_text="°C", row=3, col=1)

    archivo_html = "dashboard_facilities.html"
    fig.write_html(archivo_html)
    
    print(f"✅ Dashboard generado exitosamente: {archivo_html}")
    print(f"   Abra el archivo en su navegador para visualización interactiva")
    
    fig.show()
    
    return fig

def generar_reporte():
    """Genera reporte de estado de instalaciones"""
    
    print("\n" + "="*70)
    print(" REPORTE DE ESTADO DE INSTALACIONES")
    print("="*70 + "\n")
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"📅 Fecha del reporte: {timestamp}\n")
    
    print("🌡️  CONTROL DE TEMPERATURA:")
    for idx, row in df.iterrows():
        temp = row['Temperatura (°C)']
        instalacion = row['Instalacion']
        
        if temp > 25:
            estado = "⚠️  ALTA"
        elif temp < 20:
            estado = "🔵 BAJA"
        else:
            estado = "✅ NORMAL"
        
        print(f"   {instalacion}: {temp}°C - {estado}")
    
    print(f"\n⚡ CONSUMO ENERGÉTICO TOTAL: {df['Consumo Energía (kWh)'].sum():.0f} kWh")
    print(f"   Consumo promedio por instalación: {df['Consumo Energía (kWh)'].mean():.0f} kWh")
    
    mayor_consumo = df.loc[df['Consumo Energía (kWh)'].idxmax()]
    print(f"   Mayor consumidor: {mayor_consumo['Instalacion']} ({mayor_consumo['Consumo Energía (kWh)']} kWh)")
    
    print(f"\n👥 OCUPACIÓN PROMEDIO: {df['Nivel Ocupación (%)'].mean():.1f}%")
    instalaciones_saturadas = df[df['Nivel Ocupación (%)'] >= 80]
    if len(instalaciones_saturadas) > 0:
        print(f"   ⚠️  Instalaciones con alta ocupación (≥80%):")
        for idx, row in instalaciones_saturadas.iterrows():
            print(f"      • {row['Instalacion']}: {row['Nivel Ocupación (%)']}%")
    else:
        print(f"   ✅ Todas las instalaciones con ocupación normal")
    
    total_alertas = df['Alertas Activas'].sum()
    print(f"\n🚨 ALERTAS ACTIVAS: {total_alertas}")
    if total_alertas > 0:
        alertas_instalaciones = df[df['Alertas Activas'] > 0]
        for idx, row in alertas_instalaciones.iterrows():
            print(f"   • {row['Instalacion']}: {row['Alertas Activas']} alerta(s)")
    else:
        print("   ✅ No hay alertas activas")
    
    print(f"\n🔌 ESTADO DE SISTEMAS CRÍTICOS:")
    for idx, row in df.iterrows():
        ups = row['Estado UPS']
        ac = row['Aire Acondicionado']
        
        ups_icon = "✅" if ups == "OK" else "⚠️ "
        ac_icon = "✅" if ac == "OPERATIVO" else "⚠️ "
        
        print(f"   {row['Instalacion']}:")
        print(f"      UPS: {ups_icon} {ups}")
        print(f"      A/C: {ac_icon} {ac}")
    
    print(f"\n🔧 MANTENIMIENTO PREVENTIVO:")
    
    vencidos = df_mantenimiento[df_mantenimiento['Estado'] == 'VENCIDO']
    urgentes = df_mantenimiento[df_mantenimiento['Estado'] == 'URGENTE']
    proximos = df_mantenimiento[df_mantenimiento['Estado'] == 'PRÓXIMO']
    
    print(f"   🔴 Mantenimientos VENCIDOS: {len(vencidos)}")
    for idx, row in vencidos.iterrows():
        print(f"      • {row['Equipo']} (Vencido desde {row['Próximo Mantenimiento']})")
    
    print(f"   🟡 Mantenimientos URGENTES (≤7 días): {len(urgentes)}")
    for idx, row in urgentes.iterrows():
        print(f"      • {row['Equipo']} (Programado: {row['Próximo Mantenimiento']})")
    
    print(f"   🟢 Mantenimientos PRÓXIMOS (≤30 días): {len(proximos)}")
    for idx, row in proximos.iterrows():
        print(f"      • {row['Equipo']} (Programado: {row['Próximo Mantenimiento']})")
    
    print(f"\n💡 RECOMENDACIONES:")
    
    recomendaciones = []
    
    if total_alertas > 0:
        recomendaciones.append("Revisar y resolver alertas activas inmediatamente")
    
    if len(vencidos) > 0:
        recomendaciones.append(f"Ejecutar {len(vencidos)} mantenimiento(s) vencido(s) con prioridad CRÍTICA")
    
    if len(urgentes) > 0:
        recomendaciones.append(f"Programar {len(urgentes)} mantenimiento(s) urgente(s) dentro de 7 días")
    
    if df['Temperatura (°C)'].max() > 25:
        recomendaciones.append("Revisar sistemas de climatización en áreas con temperatura alta")
    
    if df['Consumo Energía (kWh)'].sum() > 4500:
        recomendaciones.append("Consumo energético elevado - evaluar optimización")
    
    if len(instalaciones_saturadas) > 0:
        recomendaciones.append("Evaluar capacidad en instalaciones con alta ocupación")
    
    if len(recomendaciones) > 0:
        for i, rec in enumerate(recomendaciones, 1):
            print(f"   {i}. {rec}")
    else:
        print("   ✅ Todas las instalaciones operando dentro de parámetros normales")
    
    print(f"\n{'='*70}\n")
    
    reporte_data = {
        "timestamp": timestamp,
        "instalaciones": df.to_dict('records'),
        "estadisticas": {
            "temperatura_promedio": float(df['Temperatura (°C)'].mean()),
            "consumo_total_kwh": float(df['Consumo Energía (kWh)'].sum()),
            "ocupacion_promedio": float(df['Nivel Ocupación (%)'].mean()),
            "alertas_totales": int(total_alertas)
        },
        "mantenimiento": {
            "vencidos": int(len(vencidos)),
            "urgentes": int(len(urgentes)),
            "proximos": int(len(proximos))
        },
        "recomendaciones": recomendaciones
    }
    
    with open('reporte_facilities.json', 'w', encoding='utf-8') as f:
        json.dump(reporte_data, f, indent=2, ensure_ascii=False)
    
    print("📄 Reporte guardado en: reporte_facilities.json")


def menu():
    """Menú interactivo del sistema"""
    
    while True:
        print("\n" + "="*70)
        print(" MENÚ - FACILITIES MANAGEMENT")
        print("="*70)
        print("1. Generar dashboard interactivo")
        print("2. Ver reporte de estado")
        print("3. Ver datos de monitoreo actual")
        print("4. Ver calendario de mantenimiento")
        print("5. Salir")
        print("="*70)
        
        opcion = input("\nSeleccione una opción [1-5]: ").strip()
        
        if opcion == "1":
            crear_dashboard()
        
        elif opcion == "2":
            generar_reporte()
        
        elif opcion == "3":
            print("\n📊 DATOS DE MONITOREO ACTUAL:\n")
            print(df.to_string(index=False))
        
        elif opcion == "4":
            print("\n📅 CALENDARIO DE MANTENIMIENTO PREVENTIVO:\n")
            print(df_mantenimiento.to_string(index=False))
        
        elif opcion == "5":
            print("\n👋 Cerrando sistema de facilities management...")
            break
        
        else:
            print("\n❌ Opción inválida")

if __name__ == "__main__":
    print("\n🏢 SISTEMA DE MONITOREO DE INSTALACIONES")
    print("   Visualización en tiempo real del estado de facilities críticas")
    print("   Incluye: temperatura, energía, ocupación, alertas y mantenimiento\n")
    
    try:
        menu()
        print("\n✅ Sistema cerrado correctamente")
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrumpido por el usuario")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")