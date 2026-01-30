"""
Sistema de Backup Automático
IT Disaster Recovery - Práctica Académica
Universidad Mariano Gálvez de Guatemala
Curso: Planificación para la Continuidad del Negocio
"""

import os
import shutil
from datetime import datetime
import json
import hashlib

print("""
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║     SISTEMA DE BACKUP AUTOMÁTICO - TECHSECURE SOLUTIONS DR PLAN     ║
║                Universidad Mariano Gálvez de Guatemala               ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
""")

ORIGEN = "/home/ubuntu/Documentos/Planeacion-de-la-Continuidad-del-Negocio"
DESTINO_BASE = "/home/ubuntu/Documentos/backups"
RETENER_BACKUPS = 7
LOG_FILE = "backup_log.json"

def calcular_md5(filepath):
    hash_md5 = hashlib.md5()
    try:
        with open(filepath, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except:
        return None

def obtener_tamano_carpeta(ruta):
    total = 0
    try:
        for dirpath, dirnames, filenames in os.walk(ruta):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                if os.path.exists(filepath):
                    total += os.path.getsize(filepath)
    except Exception as e:
        print(f"⚠️  Error calculando tamaño: {e}")
    return total

def formatear_tamano(bytes):
    for unidad in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024.0:
            return f"{bytes:.2f} {unidad}"
        bytes /= 1024.0
    return f"{bytes:.2f} PB"

def realizar_backup():
    print("\n" + "="*70)
    print(" INICIANDO PROCESO DE BACKUP")
    print("="*70 + "\n")
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    fecha_legible = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    if not os.path.exists(ORIGEN):
        print(f"❌ ERROR: La carpeta origen no existe: {ORIGEN}")
        print("   Por favor, edite la variable ORIGEN en el script")
        return False
    
    print(f"📂 Origen: {ORIGEN}")
    tamano_origen = obtener_tamano_carpeta(ORIGEN)
    print(f"   Tamaño: {formatear_tamano(tamano_origen)}")
    
    os.makedirs(DESTINO_BASE, exist_ok=True)
    
    destino = os.path.join(DESTINO_BASE, f"backup_{timestamp}")
    print(f"\n💾 Destino: {destino}")
    
    archivos_copiados = 0
    archivos_error = 0
    inicio = datetime.now()
    
    try:
        os.makedirs(destino, exist_ok=True)
        print("\n⏳ Copiando archivos...")
        
        for item in os.listdir(ORIGEN):
            ruta_item = os.path.join(ORIGEN, item)
            ruta_destino = os.path.join(destino, item)
            
            try:
                if os.path.isdir(ruta_item):
                    shutil.copytree(ruta_item, ruta_destino)
                    for _, _, files in os.walk(ruta_destino):
                        archivos_copiados += len(files)
                else:
                    shutil.copy2(ruta_item, ruta_destino)
                    archivos_copiados += 1
                
                print(f"   ✓ {item}")
                
            except Exception as e:
                print(f"   ✗ Error copiando {item}: {str(e)}")
                archivos_error += 1
        
        fin = datetime.now()
        duracion = (fin - inicio).total_seconds()
        
        tamano_backup = obtener_tamano_carpeta(destino)
        
        print(f"\n{'='*70}")
        print(" BACKUP COMPLETADO")
        print(f"{'='*70}\n")
        
        print(f"✅ Archivos copiados: {archivos_copiados}")
        if archivos_error > 0:
            print(f"⚠️  Archivos con error: {archivos_error}")
        print(f"📊 Tamaño del backup: {formatear_tamano(tamano_backup)}")
        print(f"⏱️  Duración: {duracion:.2f} segundos")
        print(f"📁 Ubicación: {destino}")
        
        info_backup = {
            "timestamp": timestamp,
            "fecha": fecha_legible,
            "origen": ORIGEN,
            "destino": destino,
            "archivos_copiados": archivos_copiados,
            "archivos_error": archivos_error,
            "tamano_bytes": tamano_backup,
            "tamano_legible": formatear_tamano(tamano_backup),
            "duracion_segundos": duracion,
            "exitoso": archivos_error == 0
        }
        
        guardar_log(info_backup)
        limpiar_backups_antiguos()
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR CRÍTICO durante el backup:")
        print(f"   {str(e)}")
        return False

def guardar_log(info_backup):
    log_path = os.path.join(DESTINO_BASE, LOG_FILE)
    
    if os.path.exists(log_path):
        with open(log_path, 'r', encoding='utf-8') as f:
            log_data = json.load(f)
    else:
        log_data = {"backups": []}
    
    log_data["backups"].append(info_backup)
    
    with open(log_path, 'w', encoding='utf-8') as f:
        json.dump(log_data, f, indent=2, ensure_ascii=False)
    
    print(f"\n📝 Log actualizado: {log_path}")

def mostrar_historial():
    log_path = os.path.join(DESTINO_BASE, LOG_FILE)
    
    if not os.path.exists(log_path):
        print("\n❌ No hay historial de backups disponible")
        return
    
    with open(log_path, 'r', encoding='utf-8') as f:
        log_data = json.load(f)
    
    print("\n" + "="*70)
    print(" HISTORIAL DE BACKUPS")
    print("="*70 + "\n")
    
    for i, backup in enumerate(reversed(log_data["backups"]), 1):
        estado = "✅ EXITOSO" if backup["exitoso"] else "⚠️  CON ERRORES"
        print(f"{i}. {backup['fecha']} - {estado}")
        print(f"   Archivos: {backup['archivos_copiados']} | "
              f"Tamaño: {backup['tamano_legible']} | "
              f"Duración: {backup['duracion_segundos']:.1f}s")
        print(f"   Ubicación: {backup['destino']}")
        print()

def limpiar_backups_antiguos():
    print(f"\n🧹 Verificando política de retención ({RETENER_BACKUPS} backups)...")
    
    backups = []
    for item in os.listdir(DESTINO_BASE):
        ruta = os.path.join(DESTINO_BASE, item)
        if os.path.isdir(ruta) and item.startswith("backup_"):
            backups.append((item, ruta, os.path.getctime(ruta)))
    
    backups.sort(key=lambda x: x[2], reverse=True)
    
    if len(backups) > RETENER_BACKUPS:
        print(f"   Se encontraron {len(backups)} backups")
        print(f"   Eliminando {len(backups) - RETENER_BACKUPS} backups antiguos...")
        
        for nombre, ruta, _ in backups[RETENER_BACKUPS:]:
            try:
                shutil.rmtree(ruta)
                print(f"   ✓ Eliminado: {nombre}")
            except Exception as e:
                print(f"   ✗ Error eliminando {nombre}: {str(e)}")
    else:
        print(f"   ✓ {len(backups)} backups dentro de la política")

def simular_restauracion():
    print("\n" + "="*70)
    print(" SIMULACIÓN DE RESTAURACIÓN DESDE BACKUP")
    print("="*70 + "\n")
    
    backups = []
    for item in os.listdir(DESTINO_BASE):
        ruta = os.path.join(DESTINO_BASE, item)
        if os.path.isdir(ruta) and item.startswith("backup_"):
            timestamp = item.replace("backup_", "")
            fecha = datetime.strptime(timestamp, "%Y%m%d_%H%M%S")
            backups.append((item, ruta, fecha))
    
    if not backups:
        print("❌ No hay backups disponibles para restaurar")
        return
    
    backups.sort(key=lambda x: x[2], reverse=True)
    
    print("📦 Backups disponibles:\n")
    for i, (nombre, ruta, fecha) in enumerate(backups, 1):
        tamano = formatear_tamano(obtener_tamano_carpeta(ruta))
        print(f"{i}. {fecha.strftime('%Y-%m-%d %H:%M:%S')} - {tamano}")
        print(f"   Ruta: {ruta}\n")
    
    print("💡 Para restaurar en producción:")
    print("   1. Detener servicios afectados")
    print("   2. Copiar archivos desde la carpeta de backup")
    print("   3. Verificar integridad de archivos restaurados")
    print("   4. Reiniciar servicios")
    print("   5. Validar funcionamiento")
    print("\n   ⚠️  NOTA: Esta es una simulación educativa")

def menu():
    while True:
        print("\n" + "="*70)
        print(" SISTEMA DE BACKUP Y DISASTER RECOVERY")
        print("="*70)
        print("1. Ejecutar backup ahora")
        print("2. Ver historial de backups")
        print("3. Simular proceso de restauración")
        print("4. Verificar configuración")
        print("5. Salir")
        print("="*70)
        
        opcion = input("\nSeleccione una opción [1-5]: ").strip()
        
        if opcion == "1":
            realizar_backup()
        
        elif opcion == "2":
            mostrar_historial()
        
        elif opcion == "3":
            simular_restauracion()
        
        elif opcion == "4":
            print("\n📋 CONFIGURACIÓN ACTUAL:")
            print(f"   Origen: {ORIGEN}")
            print(f"   Destino: {DESTINO_BASE}")
            print(f"   Política de retención: {RETENER_BACKUPS} backups")
            print(f"\n   Origen existe: {'✅ Sí' if os.path.exists(ORIGEN) else '❌ No'}")
            print(f"   Destino existe: {'✅ Sí' if os.path.exists(DESTINO_BASE) else '❌ No'}")
        
        elif opcion == "5":
            print("\n👋 Cerrando sistema de backup...")
            break
        
        else:
            print("\n❌ Opción inválida")

if __name__ == "__main__":
    print("\n⚙️  SISTEMA DE BACKUP PARA DISASTER RECOVERY")
    print("   Implementa estrategia 3-2-1 para protección de datos críticos")
    print("   Política de retención: mantiene los últimos", RETENER_BACKUPS, "backups\n")
    
    if not os.path.exists(ORIGEN):
        print("⚠️  ADVERTENCIA: La carpeta origen no existe")
        print(f"   Por favor, edite la variable ORIGEN en el script")
        print(f"   Ruta actual: {ORIGEN}\n")
    
    menu()
    
    print("\n✅ Sistema de backup cerrado correctamente")
    print("📊 Los backups están disponibles en:", DESTINO_BASE)