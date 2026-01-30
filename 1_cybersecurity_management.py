"""
Escaneo básico de vulnerabilidades con Nmap
Cybersecurity Management - Práctica Académica
Universidad Mariano Gálvez de Guatemala
Curso: Planificación para la Continuidad del Negocio
"""

import nmap
from datetime import datetime
import json

objetivo = "127.0.0.1"
puertos = "1-1024"
archivo_resultados = "resultados_escaneo.json"

def realizar_escaneo():
    print("\n" + "="*70)
    print(" ESCANEO BÁSICO DE VULNERABILIDADES - TECHSECURE SOLUTIONS")
    print("="*70)
    print(f"\nObjetivo: {objetivo}")
    print(f"Puertos: {puertos}")
    print(f"Fecha/Hora de inicio: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("\nIniciando escaneo (esto puede tomar varios minutos)...\n")
    
    scanner = nmap.PortScanner()
    
    try:
        scanner.scan(objetivo, puertos, arguments="-sS -sV -T4")
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        resultados = {
            "timestamp": timestamp,
            "objetivo": objetivo,
            "puertos_escaneados": puertos,
            "hosts": []
        }
        
        for host in scanner.all_hosts():
            print(f"\n{'='*70}")
            print(f"Host: {host} ({scanner[host].hostname()})")
            print(f"Estado: {scanner[host].state()}")
            print(f"{'='*70}")
            
            host_info = {
                "ip": host,
                "hostname": scanner[host].hostname(),
                "estado": scanner[host].state(),
                "protocolos": {}
            }
            
            for proto in scanner[host].all_protocols():
                print(f"\nProtocolo: {proto.upper()}")
                print(f"{'-'*70}")
                
                puertos_detectados = sorted(scanner[host][proto].keys())
                host_info["protocolos"][proto] = []
                
                for puerto in puertos_detectados:
                    estado = scanner[host][proto][puerto]["state"]
                    servicio = scanner[host][proto][puerto]["name"]
                    version = scanner[host][proto][puerto].get("version", "N/A")
                    producto = scanner[host][proto][puerto].get("product", "N/A")
                    
                    riesgo = clasificar_riesgo(puerto, servicio, version)
                    
                    print(f"  Puerto: {puerto:5} | Estado: {estado:8} | "
                          f"Servicio: {servicio:15} | Versión: {version}")
                    
                    if riesgo != "BAJO":
                        print(f"  {'':7}   ⚠️  RIESGO: {riesgo}")
                    
                    puerto_info = {
                        "puerto": puerto,
                        "estado": estado,
                        "servicio": servicio,
                        "version": version,
                        "producto": producto,
                        "riesgo": riesgo
                    }
                    host_info["protocolos"][proto].append(puerto_info)
            
            resultados["hosts"].append(host_info)
        
        print(f"\n{'='*70}")
        print(" ANÁLISIS DE RIESGOS IDENTIFICADOS")
        print(f"{'='*70}\n")
        
        riesgos_criticos = []
        riesgos_altos = []
        riesgos_medios = []
        
        for host in resultados["hosts"]:
            for proto in host["protocolos"]:
                for puerto in host["protocolos"][proto]:
                    if puerto["riesgo"] == "CRÍTICO":
                        riesgos_criticos.append(
                            f"Puerto {puerto['puerto']} - {puerto['servicio']}"
                        )
                    elif puerto["riesgo"] == "ALTO":
                        riesgos_altos.append(
                            f"Puerto {puerto['puerto']} - {puerto['servicio']}"
                        )
                    elif puerto["riesgo"] == "MEDIO":
                        riesgos_medios.append(
                            f"Puerto {puerto['puerto']} - {puerto['servicio']}"
                        )
        
        print(f"🔴 Riesgos CRÍTICOS: {len(riesgos_criticos)}")
        for r in riesgos_criticos:
            print(f"   - {r}")
        
        print(f"\n🟡 Riesgos ALTOS: {len(riesgos_altos)}")
        for r in riesgos_altos:
            print(f"   - {r}")
        
        print(f"\n🟠 Riesgos MEDIOS: {len(riesgos_medios)}")
        for r in riesgos_medios:
            print(f"   - {r}")
        
        with open(archivo_resultados, 'w', encoding='utf-8') as f:
            json.dump(resultados, f, indent=2, ensure_ascii=False)
        
        print(f"\n{'='*70}")
        print(f"Escaneo finalizado: {timestamp}")
        print(f"Resultados guardados en: {archivo_resultados}")
        print(f"{'='*70}\n")
        
        return resultados
        
    except Exception as e:
        print(f"\n❌ ERROR durante el escaneo: {str(e)}")
        print("Verifique que nmap esté instalado y tenga permisos adecuados.")
        return None

def clasificar_riesgo(puerto, servicio, version):
    puertos_criticos = {
        21: "FTP - Transferencia no cifrada",
        23: "Telnet - Protocolo inseguro",
        445: "SMB - Vulnerable a EternalBlue",
        3389: "RDP - Objetivo frecuente de ataques"
    }
    
    servicios_alto_riesgo = [
        "telnet", "ftp", "rlogin", "rsh", "vnc"
    ]
    
    if puerto in puertos_criticos:
        return "CRÍTICO"
    
    if servicio.lower() in servicios_alto_riesgo:
        return "ALTO"
    
    if servicio.lower() in ["ssh", "http", "https", "mysql", "postgresql"]:
        return "MEDIO"
    
    return "BAJO"

if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║          SCANNER DE VULNERABILIDADES - TECHSECURE SOLUTIONS          ║
║                Universidad Mariano Gálvez de Guatemala               ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝

ADVERTENCIA LEGAL:
Este script es una herramienta educativa para identificar vulnerabilidades
en sistemas PROPIOS o con AUTORIZACIÓN EXPLÍCITA del propietario.

El escaneo no autorizado de sistemas puede violar leyes locales e
internacionales, incluyendo pero no limitado a:
- Ley de Acceso Ilícito a Sistemas Informáticos (Guatemala)
- Computer Fraud and Abuse Act (Estados Unidos)
- Directivas de Ciberseguridad de la UE

Al ejecutar este script, usted acepta la responsabilidad total de su uso.
    """)
    
    confirmacion = input("¿Confirma que tiene autorización para escanear el objetivo? (SI/NO): ")
    
    if confirmacion.upper() == "SI":
        resultados = realizar_escaneo()
        
        if resultados:
            print("\n✅ Escaneo completado exitosamente.")
            print("\n📊 RECOMENDACIONES DE CONTINUIDAD:")
            print("   1. Cerrar puertos no esenciales")
            print("   2. Actualizar servicios con vulnerabilidades conocidas")
            print("   3. Implementar firewall con reglas restrictivas")
            print("   4. Configurar monitoreo continuo (SIEM)")
            print("   5. Establecer proceso de gestión de parches")
    else:
        print("\n❌ Escaneo cancelado. Obtenga autorización antes de continuar.")