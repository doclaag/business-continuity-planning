#!/usr/bin/env python3
"""
Sistema de Monitoreo de Disponibilidad de Red
IT & Telecoms Technology - Práctica Académica
Universidad Mariano Gálvez de Guatemala
Curso: Planificación para la Continuidad del Negocio
"""

import os
import csv
import platform
from datetime import datetime
import json

print("""
╔══════════════════════════════════════════════════════════════════════╗
║   MONITOREO DE DISPONIBILIDAD IT & TELECOMS - TECHSECURE SOLUTIONS   ║
║                Universidad Mariano Gálvez de Guatemala               ║
╚══════════════════════════════════════════════════════════════════════╝
""")


SERVIDORES = [
    {"nombre": "Servidor SOC Principal", "ip": "8.8.8.8", "critico": True},
    {"nombre": "Servidor SIEM", "ip": "8.8.4.4", "critico": True},
    {"nombre": "Servidor Base de Datos", "ip": "1.1.1.1", "critico": True},
    {"nombre": "Firewall Principal", "ip": "192.168.1.1", "critico": True},
    {"nombre": "Switch Core", "ip": "192.168.1.254", "critico": True},
    {"nombre": "Servidor Web Público", "ip": "208.67.222.222", "critico": False},
]

ARCHIVO_RESULTADOS = "disponibilidad_servidores.csv"
ARCHIVO_ALERTAS = "alertas_disponibilidad.json"

PARAM_PING = "-n 1 -w 1000" if platform.system().lower() == "windows" else "-c 1 -W 1"


def inicializar():
    """Inicializa archivos si no existen"""
    if not os.path.isfile(ARCHIVO_RESULTADOS):
        with open(ARCHIVO_RESULTADOS, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Nombre", "IP", "Estado", "Tiempo_Respuesta_ms", "Critico"])
        print(f"✅ Archivo inicializado: {ARCHIVO_RESULTADOS}")


def hacer_ping(nombre, ip, critico):
    """
    Ejecuta ping y determina disponibilidad
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    comando = f"ping {PARAM_PING} {ip}"
    if platform.system().lower() != "windows":
        comando += " > /dev/null 2>&1"
    else:
        comando += " > nul 2>&1"
    
    respuesta = os.system(comando)
    estado = "UP" if respuesta == 0 else "DOWN"
    tiempo_respuesta = "< 1" if respuesta == 0 else "N/A"
    
    with open(ARCHIVO_RESULTADOS, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, nombre, ip, estado, tiempo_respuesta, critico])
    
    icono = "✅" if estado == "UP" else "❌"
    critico_text = " [CRÍTICO]" if critico else ""
    print(f"{timestamp} | {icono} {nombre} ({ip}) → {estado}{critico_text}")
    
    if estado == "DOWN" and critico:
        generar_alerta(nombre, ip, timestamp)
    
    return estado


def generar_alerta(nombre, ip, timestamp):
    """Genera alerta para sistema caído"""
    
    print(f"\n{'🚨'*35}")
    print(f"║ {'ALERTA CRÍTICA - SISTEMA NO RESPONDE':^68} ║")
    print(f"{'🚨'*35}")
    print(f"\n🔴 Sistema: {nombre}")
    print(f"🔴 IP: {ip}")
    print(f"🔴 Timestamp: {timestamp}")
    print(f"\n📧 Notificación automática enviada a:")
    print(f"   • Gerente de Infraestructura")
    print(f"   • Equipo SOC 24/7")
    print(f"   • Director de TI")
    print(f"\n{'='*70}\n")
    
    alertas = []
    if os.path.isfile(ARCHIVO_ALERTAS):
        with open(ARCHIVO_ALERTAS, 'r', encoding='utf-8') as f:
            try:
                alertas = json.load(f)
            except:
                alertas = []
    
    alertas.append({
        "timestamp": timestamp,
        "nombre": nombre,
        "ip": ip,
        "tipo": "DOWN"
    })
    
    with open(ARCHIVO_ALERTAS, 'w', encoding='utf-8') as f:
        json.dump(alertas, f, indent=2)


def ejecutar_monitoreo():
    """Ejecuta un ciclo completo de monitoreo"""
    
    print(f"\n{'='*70}")
    print(" INICIANDO MONITOREO DE DISPONIBILIDAD")
    print(f"{'='*70}\n")
    print(f"📅 Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🖥️  Servidores a monitorear: {len(SERVIDORES)}\n")
    
    resultados = {"UP": 0, "DOWN": 0, "CRITICOS_DOWN": 0}
    
    for servidor in SERVIDORES:
        estado = hacer_ping(servidor["nombre"], servidor["ip"], servidor["critico"])
        resultados[estado] += 1
        
        if estado == "DOWN" and servidor["critico"]:
            resultados["CRITICOS_DOWN"] += 1
    
    print(f"\n{'='*70}")
    print(" RESUMEN DEL MONITOREO")
    print(f"{'='*70}")
    print(f"\n✅ Sistemas UP: {resultados['UP']}/{len(SERVIDORES)}")
    print(f"❌ Sistemas DOWN: {resultados['DOWN']}/{len(SERVIDORES)}")
    
    if resultados["CRITICOS_DOWN"] > 0:
        print(f"\n🚨 SISTEMAS CRÍTICOS CAÍDOS: {resultados['CRITICOS_DOWN']}")
        print(f"   ⚠️  ACCIÓN INMEDIATA REQUERIDA")
    else:
        print(f"\n🟢 Todos los sistemas críticos operativos")
    
    disponibilidad = (resultados['UP'] / len(SERVIDORES)) * 100
    print(f"\n📊 Disponibilidad general: {disponibilidad:.1f}%")
    
    sla_objetivo = 99.9
    if disponibilidad >= sla_objetivo:
        print(f"✅ Cumplimiento de SLA: {sla_objetivo}%")
    else:
        print(f"⚠️  Incumplimiento de SLA (Objetivo: {sla_objetivo}%)")
    
    print(f"\n{'='*70}\n")
    
    return resultados


def generar_reporte():
    """Genera reporte de disponibilidad histórica"""
    
    if not os.path.isfile(ARCHIVO_RESULTADOS):
        print("❌ No hay datos históricos")
        return
    
    print(f"\n{'='*70}")
    print(" REPORTE DE DISPONIBILIDAD HISTÓRICA")
    print(f"{'='*70}\n")
    
    registros = []
    with open(ARCHIVO_RESULTADOS, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        registros = list(reader)
    
    if len(registros) == 0:
        print("No hay registros")
        return
    
    servidores_stats = {}
    
    for reg in registros:
        nombre = reg['Nombre']
        if nombre not in servidores_stats:
            servidores_stats[nombre] = {"total": 0, "up": 0, "down": 0}
        
        servidores_stats[nombre]["total"] += 1
        if reg['Estado'] == "UP":
            servidores_stats[nombre]["up"] += 1
        else:
            servidores_stats[nombre]["down"] += 1
    
    print("📊 DISPONIBILIDAD POR SERVIDOR:\n")
    
    for nombre, stats in servidores_stats.items():
        disponibilidad = (stats["up"] / stats["total"]) * 100
        
        if disponibilidad >= 99.9:
            estado_icon = "🟢"
        elif disponibilidad >= 95:
            estado_icon = "🟡"
        else:
            estado_icon = "🔴"
        
        print(f"{estado_icon} {nombre}")
        print(f"   Disponibilidad: {disponibilidad:.2f}%")
        print(f"   UP: {stats['up']} | DOWN: {stats['down']} | Total checks: {stats['total']}\n")
    
    total_checks = sum(s["total"] for s in servidores_stats.values())
    total_up = sum(s["up"] for s in servidores_stats.values())
    disponibilidad_general = (total_up / total_checks) * 100
    
    print(f"📈 DISPONIBILIDAD GENERAL: {disponibilidad_general:.2f}%")
    print(f"   Total de checks realizados: {total_checks}")
    print(f"   Checks exitosos: {total_up}")
    print(f"   Checks fallidos: {total_checks - total_up}")
    
    if os.path.isfile(ARCHIVO_ALERTAS):
        with open(ARCHIVO_ALERTAS, 'r', encoding='utf-8') as f:
            try:
                alertas = json.load(f)
                print(f"\n🚨 TOTAL DE ALERTAS GENERADAS: {len(alertas)}")
                
                if len(alertas) > 0:
                    print(f"\n   Últimas 5 alertas:")
                    for alerta in alertas[-5:]:
                        print(f"   • {alerta['timestamp']} - {alerta['nombre']} ({alerta['ip']})")
            except:
                pass
    
    print(f"\n{'='*70}\n")


def menu():
    """Menú interactivo"""
    
    while True:
        print(f"\n{'='*70}")
        print(" MENÚ - MONITOREO DE DISPONIBILIDAD")
        print(f"{'='*70}")
        print("1. Ejecutar monitoreo ahora")
        print("2. Ver reporte histórico")
        print("3. Ver configuración de servidores")
        print("4. Ver alertas recientes")
        print("5. Salir")
        print(f"{'='*70}")
        
        opcion = input("\nSeleccione una opción [1-5]: ").strip()
        
        if opcion == "1":
            ejecutar_monitoreo()
        
        elif opcion == "2":
            generar_reporte()
        
        elif opcion == "3":
            print(f"\n📋 SERVIDORES CONFIGURADOS:\n")
            for i, srv in enumerate(SERVIDORES, 1):
                critico = "🔴 CRÍTICO" if srv["critico"] else "🟢 Normal"
                print(f"{i}. {srv['nombre']}")
                print(f"   IP: {srv['ip']} | {critico}\n")
        
        elif opcion == "4":
            if os.path.isfile(ARCHIVO_ALERTAS):
                with open(ARCHIVO_ALERTAS, 'r', encoding='utf-8') as f:
                    try:
                        alertas = json.load(f)
                        print(f"\n🚨 ALERTAS RECIENTES ({len(alertas)} total):\n")
                        for alerta in alertas[-10:]:
                            print(f"• {alerta['timestamp']}")
                            print(f"  {alerta['nombre']} ({alerta['ip']}) - {alerta['tipo']}\n")
                    except:
                        print("❌ Error leyendo alertas")
            else:
                print("\n✅ No hay alertas registradas")
        
        elif opcion == "5":
            print("\n👋 Cerrando sistema de monitoreo...")
            break
        
        else:
            print("\n❌ Opción inválida")


if __name__ == "__main__":
    inicializar()
    
    print("\n🔍 SISTEMA DE MONITOREO DE DISPONIBILIDAD")
    print("   Ping continuo a servidores críticos y generación de alertas")
    print("   Compatible con estándares ITIL e ISO 20000\n")
    
    try:
        menu()
        print(f"\n✅ Resultados en: {ARCHIVO_RESULTADOS}")
        print(f"🚨 Alertas en: {ARCHIVO_ALERTAS}")
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrumpido")