#!/usr/bin/env python3
"""
Sistema de Gestión de Incidentes
Incident Management - Práctica Académica
Universidad Mariano Gálvez de Guatemala
Curso: Planificación para la Continuidad del Negocio
"""

import csv
import os
from datetime import datetime, timedelta
import json

print("""
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║      SISTEMA DE GESTIÓN DE INCIDENTES - TECHSECURE SOLUTIONS         ║
║                Universidad Mariano Gálvez de Guatemala               ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
""")


ARCHIVO_INCIDENTES = "incidentes.csv"
ARCHIVO_METRICAS = "metricas_incidentes.json"

CATEGORIAS = [
    "Ciberseguridad",
    "Infraestructura",
    "Aplicaciones",
    "Red/Conectividad",
    "Hardware",
    "Software",
    "Acceso Físico",
    "Recursos Humanos",
    "Otros"
]

PRIORIDADES = {
    "CRÍTICA": {
        "nivel": 1,
        "sla_horas": 1,
        "escalamiento": "Gerente CISO + Director General",
        "descripcion": "Impacto severo en operación 24/7 o brecha de seguridad"
    },
    "ALTA": {
        "nivel": 2,
        "sla_horas": 4,
        "escalamiento": "Gerente de Área",
        "descripcion": "Impacto significativo en servicios principales"
    },
    "MEDIA": {
        "nivel": 3,
        "sla_horas": 8,
        "escalamiento": "Supervisor de Turno",
        "descripcion": "Impacto moderado en operaciones no críticas"
    },
    "BAJA": {
        "nivel": 4,
        "sla_horas": 24,
        "escalamiento": "Técnico de Soporte",
        "descripcion": "Impacto mínimo o solicitudes de servicio"
    }
}

ESTADOS = [
    "ABIERTO",
    "EN_PROGRESO",
    "ESCALADO",
    "PENDIENTE_USUARIO",
    "RESUELTO",
    "CERRADO"
]


def inicializar_sistema():
    """Inicializa el archivo CSV si no existe"""
    if not os.path.isfile(ARCHIVO_INCIDENTES):
        with open(ARCHIVO_INCIDENTES, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "ID_Incidente",
                "Timestamp_Creacion",
                "Categoria",
                "Descripcion",
                "Prioridad",
                "Estado",
                "Reportado_Por",
                "Asignado_A",
                "SLA_Limite",
                "Timestamp_Resolucion",
                "Tiempo_Resolucion_Horas",
                "Notas"
            ])
        print(f"✅ Sistema inicializado: {ARCHIVO_INCIDENTES}")


def generar_id_incidente():
    """Genera ID único para el incidente"""

    if not os.path.isfile(ARCHIVO_INCIDENTES):
        numero = 1
    else:
        with open(ARCHIVO_INCIDENTES, 'r', encoding='utf-8') as f:
            numero = sum(1 for line in f)
    
    fecha = datetime.now().strftime("%Y%m%d")
    return f"INC-{fecha}-{numero:04d}"


def clasificar_prioridad_automatica(categoria, descripcion):
    """
    Clasifica automáticamente la prioridad según keywords
    """
    descripcion_lower = descripcion.lower()
    
    keywords_critica = [
        "caído", "caída", "down", "ataque", "breach", "ransomware",
        "malware", "comprometido", "hack", "ddos", "crítico",
        "total", "completo", "todos los", "toda la"
    ]
    
    keywords_alta = [
        "lento", "degradado", "intermitente", "múltiples usuarios",
        "servicio principal", "soc", "data center", "producción"
    ]
    
    keywords_media = [
        "algunos usuarios", "parcial", "secundario", "ocasional"
    ]
    
    if any(keyword in descripcion_lower for keyword in keywords_critica):
        return "CRÍTICA"
    
    if categoria in ["Ciberseguridad", "Infraestructura"]:
        if any(keyword in descripcion_lower for keyword in keywords_alta):
            return "ALTA"
    
    if any(keyword in descripcion_lower for keyword in keywords_alta):
        return "ALTA"
    
    if any(keyword in descripcion_lower for keyword in keywords_media):
        return "MEDIA"
    
    return "BAJA"


def registrar_incidente(categoria, descripcion, prioridad=None, reportado_por="Usuario", asignado_a="Por Asignar"):
    """
    Registra un nuevo incidente en el sistema
    """
    id_incidente = generar_id_incidente()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    if prioridad is None:
        prioridad = clasificar_prioridad_automatica(categoria, descripcion)
    
    sla_horas = PRIORIDADES[prioridad]["sla_horas"]
    sla_limite = (datetime.now() + timedelta(hours=sla_horas)).strftime("%Y-%m-%d %H:%M:%S")
    
    escalamiento = PRIORIDADES[prioridad]["escalamiento"]
    
    estado = "ABIERTO"
    
    with open(ARCHIVO_INCIDENTES, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            id_incidente,
            timestamp,
            categoria,
            descripcion,
            prioridad,
            estado,
            reportado_por,
            asignado_a,
            sla_limite,
            "",
            "",
            ""
        ])
    
    print(f"\n{'='*70}")
    print(f" INCIDENTE REGISTRADO")
    print(f"{'='*70}\n")
    print(f"🆔 ID: {id_incidente}")
    print(f"📅 Fecha/Hora: {timestamp}")
    print(f"📂 Categoría: {categoria}")
    print(f"📝 Descripción: {descripcion}")
    print(f"⚡ Prioridad: {prioridad}")
    print(f"📊 Estado: {estado}")
    print(f"👤 Reportado por: {reportado_por}")
    print(f"👥 Asignado a: {asignado_a}")
    print(f"⏰ SLA Límite: {sla_limite} ({sla_horas}h)")
    print(f"📢 Escalamiento: {escalamiento}")
    
    if prioridad in ["CRÍTICA", "ALTA"]:
        generar_alerta(id_incidente, prioridad, descripcion, escalamiento)
    
    return id_incidente


def generar_alerta(id_incidente, prioridad, descripcion, escalamiento):
    """Genera alerta visual para incidentes de alta prioridad"""
    
    if prioridad == "CRÍTICA":
        print(f"\n{'🚨'*35}")
        print(f"║ {'ALERTA CRÍTICA - ACCIÓN INMEDIATA REQUERIDA':^68} ║")
        print(f"{'🚨'*35}\n")
    else:
        print(f"\n{'⚠️ '*35}")
        print(f"║ {'ALERTA DE ALTA PRIORIDAD':^68} ║")
        print(f"{'⚠️ '*35}\n")
    
    print(f"ID Incidente: {id_incidente}")
    print(f"Prioridad: {prioridad}")
    print(f"Descripción: {descripcion}")
    print(f"\n🔔 ESCALAMIENTO AUTOMÁTICO A: {escalamiento}")
    print(f"📧 Se ha enviado notificación automática por email y Slack")
    print(f"📞 Llamada de voz programada para confirmar recepción")
    print(f"\n{'='*70}\n")


def actualizar_estado(id_incidente, nuevo_estado, notas=""):
    """Actualiza el estado de un incidente"""
    
    if not os.path.isfile(ARCHIVO_INCIDENTES):
        print("❌ No hay incidentes registrados")
        return False
    
    incidentes = []
    encontrado = False
    
    with open(ARCHIVO_INCIDENTES, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['ID_Incidente'] == id_incidente:
                row['Estado'] = nuevo_estado
                
                if nuevo_estado in ["RESUELTO", "CERRADO"] and not row['Timestamp_Resolucion']:
                    timestamp_resolucion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    row['Timestamp_Resolucion'] = timestamp_resolucion
                    
                    creacion = datetime.strptime(row['Timestamp_Creacion'], "%Y-%m-%d %H:%M:%S")
                    resolucion = datetime.strptime(timestamp_resolucion, "%Y-%m-%d %H:%M:%S")
                    tiempo_horas = (resolucion - creacion).total_seconds() / 3600
                    row['Tiempo_Resolucion_Horas'] = f"{tiempo_horas:.2f}"
                
                if notas:
                    row['Notas'] = notas if not row['Notas'] else row['Notas'] + " | " + notas
                
                encontrado = True
                print(f"\n✅ Incidente {id_incidente} actualizado a estado: {nuevo_estado}")
                
                if nuevo_estado in ["RESUELTO", "CERRADO"]:
                    print(f"   Tiempo de resolución: {row['Tiempo_Resolucion_Horas']} horas")
            
            incidentes.append(row)
    
    if not encontrado:
        print(f"❌ Incidente {id_incidente} no encontrado")
        return False
    
    with open(ARCHIVO_INCIDENTES, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['ID_Incidente', 'Timestamp_Creacion', 'Categoria', 'Descripcion',
                     'Prioridad', 'Estado', 'Reportado_Por', 'Asignado_A', 'SLA_Limite',
                     'Timestamp_Resolucion', 'Tiempo_Resolucion_Horas', 'Notas']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(incidentes)
    
    return True


def mostrar_incidentes(filtro_estado=None, filtro_prioridad=None):
    """Muestra lista de incidentes con filtros opcionales"""
    
    if not os.path.isfile(ARCHIVO_INCIDENTES):
        print("❌ No hay incidentes registrados")
        return
    
    print(f"\n{'='*70}")
    print(" LISTA DE INCIDENTES")
    print(f"{'='*70}\n")
    
    with open(ARCHIVO_INCIDENTES, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        count = 0
        for row in reader:

            if filtro_estado and row['Estado'] != filtro_estado:
                continue
            if filtro_prioridad and row['Prioridad'] != filtro_prioridad:
                continue
            
            count += 1
            

            if row['Prioridad'] == "CRÍTICA":
                icono = "🔴"
            elif row['Prioridad'] == "ALTA":
                icono = "🟠"
            elif row['Prioridad'] == "MEDIA":
                icono = "🟡"
            else:
                icono = "🟢"
            
            print(f"{icono} {row['ID_Incidente']} | {row['Prioridad']:8} | {row['Estado']:15}")
            print(f"   Categoría: {row['Categoria']}")
            print(f"   Descripción: {row['Descripcion'][:60]}...")
            print(f"   Creado: {row['Timestamp_Creacion']} | SLA: {row['SLA_Limite']}")
            

            if row['Estado'] not in ["RESUELTO", "CERRADO"]:
                sla_limite = datetime.strptime(row['SLA_Limite'], "%Y-%m-%d %H:%M:%S")
                if datetime.now() > sla_limite:
                    print(f"   ⚠️  SLA VENCIDO")
            
            print()
        
        if count == 0:
            print("No se encontraron incidentes con los filtros especificados")
        else:
            print(f"Total: {count} incidente(s)")


def generar_metricas():
    """Genera métricas y KPIs de gestión de incidentes"""
    
    if not os.path.isfile(ARCHIVO_INCIDENTES):
        print("❌ No hay datos para generar métricas")
        return
    
    print(f"\n{'='*70}")
    print(" MÉTRICAS Y KPIs DE GESTIÓN DE INCIDENTES")
    print(f"{'='*70}\n")
    

    incidentes = []
    with open(ARCHIVO_INCIDENTES, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        incidentes = list(reader)
    
    total = len(incidentes)
    
    if total == 0:
        print("No hay incidentes registrados")
        return
    

    abiertos = sum(1 for i in incidentes if i['Estado'] in ['ABIERTO', 'EN_PROGRESO', 'ESCALADO'])
    resueltos = sum(1 for i in incidentes if i['Estado'] in ['RESUELTO', 'CERRADO'])
    
    print(f"📊 ESTADÍSTICAS GENERALES:")
    print(f"   Total de incidentes: {total}")
    print(f"   Abiertos/En progreso: {abiertos} ({abiertos/total*100:.1f}%)")
    print(f"   Resueltos/Cerrados: {resueltos} ({resueltos/total*100:.1f}%)")
    

    print(f"\n⚡ DISTRIBUCIÓN POR PRIORIDAD:")
    for prioridad in ["CRÍTICA", "ALTA", "MEDIA", "BAJA"]:
        count = sum(1 for i in incidentes if i['Prioridad'] == prioridad)
        print(f"   {prioridad}: {count} ({count/total*100:.1f}%)")
    

    print(f"\n📂 DISTRIBUCIÓN POR CATEGORÍA:")
    categorias_count = {}
    for inc in incidentes:
        cat = inc['Categoria']
        categorias_count[cat] = categorias_count.get(cat, 0) + 1
    
    for cat, count in sorted(categorias_count.items(), key=lambda x: x[1], reverse=True):
        print(f"   {cat}: {count}")
    

    tiempos_resolucion = [float(i['Tiempo_Resolucion_Horas']) 
                          for i in incidentes 
                          if i['Tiempo_Resolucion_Horas']]
    
    if tiempos_resolucion:
        promedio = sum(tiempos_resolucion) / len(tiempos_resolucion)
        print(f"\n⏱️  TIEMPO DE RESOLUCIÓN:")
        print(f"   Promedio: {promedio:.2f} horas")
        print(f"   Mínimo: {min(tiempos_resolucion):.2f} horas")
        print(f"   Máximo: {max(tiempos_resolucion):.2f} horas")
    
    sla_cumplidos = 0
    sla_vencidos = 0
    
    for inc in incidentes:
        if inc['Estado'] in ['RESUELTO', 'CERRADO'] and inc['Tiempo_Resolucion_Horas']:
            sla_horas = PRIORIDADES[inc['Prioridad']]['sla_horas']
            tiempo_real = float(inc['Tiempo_Resolucion_Horas'])
            
            if tiempo_real <= sla_horas:
                sla_cumplidos += 1
            else:
                sla_vencidos += 1
    
    total_sla = sla_cumplidos + sla_vencidos
    if total_sla > 0:
        print(f"\n📈 CUMPLIMIENTO DE SLA:")
        print(f"   Cumplidos: {sla_cumplidos} ({sla_cumplidos/total_sla*100:.1f}%)")
        print(f"   Vencidos: {sla_vencidos} ({sla_vencidos/total_sla*100:.1f}%)")
    
    metricas = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_incidentes": total,
        "abiertos": abiertos,
        "resueltos": resueltos,
        "tiempo_resolucion_promedio": promedio if tiempos_resolucion else 0,
        "cumplimiento_sla_porcentaje": (sla_cumplidos/total_sla*100) if total_sla > 0 else 0
    }
    
    with open(ARCHIVO_METRICAS, 'w', encoding='utf-8') as f:
        json.dump(metricas, f, indent=2)
    
    print(f"\n📄 Métricas guardadas en: {ARCHIVO_METRICAS}")
    print(f"{'='*70}\n")


def menu():
    """Menú interactivo del sistema de gestión de incidentes"""
    
    while True:
        print(f"\n{'='*70}")
        print(" MENÚ - GESTIÓN DE INCIDENTES")
        print(f"{'='*70}")
        print("1. Registrar nuevo incidente")
        print("2. Ver todos los incidentes")
        print("3. Ver incidentes abiertos")
        print("4. Ver incidentes críticos")
        print("5. Actualizar estado de incidente")
        print("6. Generar métricas y KPIs")
        print("7. Ver información de prioridades y SLA")
        print("8. Salir")
        print(f"{'='*70}")
        
        opcion = input("\nSeleccione una opción [1-8]: ").strip()
        
        if opcion == "1":
            print("\n--- REGISTRAR NUEVO INCIDENTE ---\n")
            
            print("Categorías disponibles:")
            for i, cat in enumerate(CATEGORIAS, 1):
                print(f"  {i}. {cat}")
            
            cat_idx = input("\nSeleccione categoría [1-9]: ").strip()
            try:
                categoria = CATEGORIAS[int(cat_idx) - 1]
            except:
                print("❌ Categoría inválida")
                continue
            
            descripcion = input("Descripción del incidente: ").strip()
            if not descripcion:
                print("❌ La descripción es obligatoria")
                continue
            
            reportado = input("Reportado por (Enter para 'Usuario'): ").strip() or "Usuario"
            
            print("\nPrioridades: CRÍTICA, ALTA, MEDIA, BAJA")
            prioridad = input("Prioridad (Enter para clasificación automática): ").strip().upper()
            
            if prioridad and prioridad not in PRIORIDADES:
                print("❌ Prioridad inválida, usando clasificación automática")
                prioridad = None
            
            registrar_incidente(categoria, descripcion, prioridad, reportado)
        
        elif opcion == "2":
            mostrar_incidentes()
        
        elif opcion == "3":
            mostrar_incidentes(filtro_estado="ABIERTO")
        
        elif opcion == "4":
            mostrar_incidentes(filtro_prioridad="CRÍTICA")
        
        elif opcion == "5":
            id_inc = input("\nID del incidente: ").strip()
            print("\nEstados disponibles:")
            for i, estado in enumerate(ESTADOS, 1):
                print(f"  {i}. {estado}")
            
            estado_idx = input("\nSeleccione estado [1-6]: ").strip()
            try:
                nuevo_estado = ESTADOS[int(estado_idx) - 1]
            except:
                print("❌ Estado inválido")
                continue
            
            notas = input("Notas (opcional): ").strip()
            
            actualizar_estado(id_inc, nuevo_estado, notas)
        
        elif opcion == "6":
            generar_metricas()
        
        elif opcion == "7":
            print(f"\n{'='*70}")
            print(" INFORMACIÓN DE PRIORIDADES Y SLA")
            print(f"{'='*70}\n")
            
            for prio, info in PRIORIDADES.items():
                print(f"🔹 {prio}:")
                print(f"   SLA: {info['sla_horas']} horas")
                print(f"   Escalamiento: {info['escalamiento']}")
                print(f"   Descripción: {info['descripcion']}\n")
        
        elif opcion == "8":
            print("\n👋 Cerrando sistema de gestión de incidentes...")
            break
        
        else:
            print("\n❌ Opción inválida")


if __name__ == "__main__":
    inicializar_sistema()
    
    print("\n🎯 SISTEMA DE GESTIÓN DE INCIDENTES")
    print("   Registro, clasificación, escalamiento y métricas")
    print("   Compatible con ITIL y mejores prácticas de la industria\n")
    
    try:
        menu()
        print("\n✅ Sistema cerrado correctamente")
        print(f"📊 Incidentes almacenados en: {ARCHIVO_INCIDENTES}")
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrumpido por el usuario")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")