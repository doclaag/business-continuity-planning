#!/usr/bin/env python3
"""
Sistema de Registro de Accesos Físicos
Physical Security Management - Práctica Académica
Universidad Mariano Gálvez de Guatemala
Curso: Planificación para la Continuidad del Negocio
"""

import csv
import os
from datetime import datetime
import sys

ARCHIVO_CSV = "accesos.csv"
AREAS_AUTORIZADAS = [
    "Recepción",
    "Oficinas Administrativas",
    "SOC (Centro de Operaciones)",
    "Data Center - Nivel 1",
    "Data Center - Nivel 2 (CRÍTICO)",
    "Sala de Servidores",
    "Sala de Juntas",
    "Área de Desarrollo",
    "Estacionamiento"
]

def inicializar_sistema():
    if not os.path.isfile(ARCHIVO_CSV):
        with open(ARCHIVO_CSV, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Timestamp",
                "Persona",
                "Tipo",
                "Area",
                "Badge_ID",
                "Autorizado_Por"
            ])
        print(f"✅ Sistema inicializado. Archivo creado: {ARCHIVO_CSV}")

def registrar_acceso(persona, tipo, area, badge_id="N/A", autorizado_por="Sistema"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    if area not in AREAS_AUTORIZADAS:
        print(f"⚠️  ADVERTENCIA: '{area}' no está en la lista de áreas autorizadas")
        confirmacion = input("¿Desea continuar de todas formas? (S/N): ")
        if confirmacion.upper() != "S":
            print("❌ Registro cancelado")
            return False
    
    if tipo not in ["Entrada", "Salida"]:
        print(f"❌ ERROR: Tipo debe ser 'Entrada' o 'Salida'")
        return False
    
    with open(ARCHIVO_CSV, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([timestamp, persona, tipo, area, badge_id, autorizado_por])
    
    icono = "🟢" if tipo == "Entrada" else "🔴"
    print(f"\n{icono} REGISTRADO: {persona} - {tipo} - {area}")
    print(f"   Timestamp: {timestamp}")
    print(f"   Badge ID: {badge_id}")
    
    if "CRÍTICO" in area or "Data Center" in area:
        print(f"   ⚠️  ALERTA: Acceso a área crítica registrado")
    
    return True

def mostrar_registros(filtro=None, limite=20):
    if not os.path.isfile(ARCHIVO_CSV):
        print("❌ No hay registros disponibles")
        return
    
    print("\n" + "="*80)
    print(" HISTORIAL DE ACCESOS")
    print("="*80 + "\n")
    
    with open(ARCHIVO_CSV, mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        headers = next(reader)
        
        print(f"{headers[0]:<20} {headers[1]:<25} {headers[2]:<10} {headers[3]:<30} {headers[4]:<12}")
        print("-"*80)
        
        registros = list(reader)
        count = 0
        
        for row in reversed(registros):
            if filtro and filtro.lower() not in row[1].lower():
                continue
            
            print(f"{row[0]:<20} {row[1]:<25} {row[2]:<10} {row[3]:<30} {row[4]:<12}")
            count += 1
            
            if count >= limite:
                break
        
        if count == 0:
            print("No se encontraron registros con el filtro especificado")
        else:
            print(f"\nMostrando {count} registros más recientes")

def generar_reporte():
    if not os.path.isfile(ARCHIVO_CSV):
        print("❌ No hay datos para generar reporte")
        return
    
    print("\n" + "="*80)
    print(" REPORTE DE SEGURIDAD FÍSICA")
    print("="*80 + "\n")
    
    with open(ARCHIVO_CSV, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        registros = list(reader)
    
    total = len(registros)
    entradas = sum(1 for r in registros if r['Tipo'] == 'Entrada')
    salidas = sum(1 for r in registros if r['Tipo'] == 'Salida')
    
    areas = {}
    for r in registros:
        area = r['Area']
        areas[area] = areas.get(area, 0) + 1
    
    personas = {}
    for r in registros:
        persona = r['Persona']
        personas[persona] = personas.get(persona, 0) + 1
    
    print(f"📊 ESTADÍSTICAS GENERALES:")
    print(f"   • Total de registros: {total}")
    print(f"   • Entradas: {entradas}")
    print(f"   • Salidas: {salidas}")
    print(f"   • Balance (personas dentro): {entradas - salidas}")
    
    print(f"\n🏢 ACCESOS POR ÁREA (Top 5):")
    for area, count in sorted(areas.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"   • {area}: {count} accesos")
    
    print(f"\n👤 PERSONAS MÁS ACTIVAS (Top 5):")
    for persona, count in sorted(personas.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"   • {persona}: {count} accesos")
    
    print(f"\n⚠️  ALERTAS DE SEGURIDAD:")
    
    anomalias = 0
    
    for r in registros:
        try:
            hora = datetime.strptime(r['Timestamp'], "%Y-%m-%d %H:%M:%S").hour
            if hora < 6 or hora > 22:
                if anomalias == 0:
                    print(f"   • Accesos fuera de horario detectados:")
                print(f"     - {r['Persona']} a las {r['Timestamp']}")
                anomalias += 1
                if anomalias >= 5:
                    print(f"     ... y más")
                    break
        except:
            pass
    
    if anomalias == 0:
        print("   ✅ No se detectaron anomalías")
    
    print("\n" + "="*80)

def menu():
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║       SISTEMA DE REGISTRO DE ACCESOS - TECHSECURE SOLUTIONS         ║
║              Universidad Mariano Gálvez de Guatemala                 ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝

Sistema de Control de Acceso Físico
Permite registrar entradas y salidas de personal en instalaciones críticas
    """)
    
    while True:
        print("\n" + "="*80)
        print(" MENÚ PRINCIPAL")
        print("="*80)
        print("1. Registrar ENTRADA")
        print("2. Registrar SALIDA")
        print("3. Mostrar historial de accesos")
        print("4. Buscar registros de una persona")
        print("5. Generar reporte de seguridad")
        print("6. Ver áreas autorizadas")
        print("7. Salir")
        print("="*80)
        
        opcion = input("\nSeleccione una opción [1-7]: ").strip()
        
        if opcion == "1":
            print("\n--- REGISTRAR ENTRADA ---")
            persona = input("Nombre completo: ").strip()
            print("\nÁreas disponibles:")
            for i, area in enumerate(AREAS_AUTORIZADAS, 1):
                print(f"  {i}. {area}")
            area_idx = input("\nSeleccione número de área: ").strip()
            try:
                area = AREAS_AUTORIZADAS[int(area_idx) - 1]
            except:
                area = input("Ingrese área manualmente: ").strip()
            
            badge_id = input("Badge ID (Enter para omitir): ").strip() or "N/A"
            autorizado = input("Autorizado por (Enter para 'Sistema'): ").strip() or "Sistema"
            
            registrar_acceso(persona, "Entrada", area, badge_id, autorizado)
        
        elif opcion == "2":
            print("\n--- REGISTRAR SALIDA ---")
            persona = input("Nombre completo: ").strip()
            print("\nÁreas disponibles:")
            for i, area in enumerate(AREAS_AUTORIZADAS, 1):
                print(f"  {i}. {area}")
            area_idx = input("\nSeleccione número de área: ").strip()
            try:
                area = AREAS_AUTORIZADAS[int(area_idx) - 1]
            except:
                area = input("Ingrese área manualmente: ").strip()
            
            badge_id = input("Badge ID (Enter para omitir): ").strip() or "N/A"
            
            registrar_acceso(persona, "Salida", area, badge_id)
        
        elif opcion == "3":
            limite = input("\n¿Cuántos registros mostrar? (Enter para 20): ").strip()
            limite = int(limite) if limite.isdigit() else 20
            mostrar_registros(limite=limite)
        
        elif opcion == "4":
            nombre = input("\nIngrese nombre a buscar: ").strip()
            mostrar_registros(filtro=nombre)
        
        elif opcion == "5":
            generar_reporte()
        
        elif opcion == "6":
            print("\n📍 ÁREAS AUTORIZADAS:")
            for i, area in enumerate(AREAS_AUTORIZADAS, 1):
                critico = " ⚠️ CRÍTICO" if "CRÍTICO" in area or "Data Center" in area else ""
                print(f"  {i}. {area}{critico}")
        
        elif opcion == "7":
            print("\n👋 Cerrando sistema de registro de accesos...")
            print("✅ Todos los registros han sido guardados en:", ARCHIVO_CSV)
            break
        
        else:
            print("\n❌ Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    inicializar_sistema()
    
    try:
        menu()
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrumpido por el usuario")
        print("✅ Registros guardados en:", ARCHIVO_CSV)
        sys.exit(0)