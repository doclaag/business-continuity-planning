#!/usr/bin/env python3
"""
Sistema de Alertas de Crisis por Email (Simulación)
Connection with IT & Telecoms Technology - Práctica Académica
Universidad Mariano Gálvez de Guatemala
Curso: Planificación para la Continuidad del Negocio
"""

from datetime import datetime
import json
import os

print("""
╔══════════════════════════════════════════════════════════════════════╗
║      SISTEMA DE ALERTAS DE CRISIS - TECHSECURE SOLUTIONS            ║
║                Universidad Mariano Gálvez de Guatemala               ║
╚══════════════════════════════════════════════════════════════════════╝
""")


NIVELES_CRISIS = {
    "NIVEL_1_CRÍTICO": {
        "nombre": "CRISIS CRÍTICA",
        "color": "ROJO",
        "descripcion": "Amenaza inmediata a la continuidad del negocio",
        "sla_activacion": "Inmediato (< 15 minutos)",
        "comite": ["CEO", "CISO", "Director TI", "Gerente Legal", "Gerente Comunicaciones"],
        "canales": ["Email", "SMS", "Llamada telefónica", "WhatsApp", "Slack"]
    },
    "NIVEL_2_ALTO": {
        "nombre": "CRISIS ALTA",
        "color": "NARANJA",
        "descripcion": "Impacto significativo en operaciones principales",
        "sla_activacion": "30 minutos",
        "comite": ["CISO", "Director TI", "Gerente Operaciones"],
        "canales": ["Email", "Slack"]
    },
    "NIVEL_3_MEDIO": {
        "nombre": "INCIDENTE MAYOR",
        "color": "AMARILLO",
        "descripcion": "Requiere coordinación de múltiples áreas",
        "sla_activacion": "2 horas",
        "comite": ["Gerente de Área", "Supervisor de Turno"],
        "canales": ["Email"]
    }
}

TIPOS_EVENTO = [
    "Ciberataque Masivo",
    "Caída Total de Sistemas",
    "Brecha de Seguridad Confirmada",
    "Desastre Natural (Terremoto/Incendio)",
    "Falla de Data Center",
    "Compromiso de Credenciales Administrativas",
    "Pérdida de Conectividad Total",
    "Ataque de Ransomware",
    "Fuga Masiva de Información",
    "Sabotaje Interno"
]

ARCHIVO_ALERTAS = "alertas_crisis.json"
ARCHIVO_LOG = "log_crisis.txt"


def simular_envio_email(destinatarios, asunto, cuerpo):
    """
    Simula el envío de email de alerta
    En producción, aquí iría la configuración SMTP real
    """
    
    print(f"\n{'📧'*35}")
    print(" SIMULACIÓN DE ENVÍO DE EMAIL")
    print(f"{'📧'*35}\n")
    
    print(f"Para: {', '.join(destinatarios)}")
    print(f"Asunto: {asunto}\n")
    print(f"{'─'*70}")
    print(cuerpo)
    print(f"{'─'*70}\n")
    
    print("✅ Email simulado exitosamente")
    print("🔔 En producción, se enviaría vía SMTP a los destinatarios reales\n")


def generar_alerta_crisis(tipo_evento, nivel_crisis, descripcion_detallada):
    """
    Genera y simula el envío de una alerta de crisis
    """
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    info_nivel = NIVELES_CRISIS[nivel_crisis]
    
    print(f"\n{'🚨'*35}")
    print(f"║ {info_nivel['nombre']:^68} ║")
    print(f"{'🚨'*35}\n")
    
    print(f"🔴 NIVEL DE CRISIS: {nivel_crisis}")
    print(f"🔴 TIPO DE EVENTO: {tipo_evento}")
    print(f"🔴 TIMESTAMP: {timestamp}")
    print(f"🔴 COLOR DE ALERTA: {info_nivel['color']}\n")
    
    print(f"📋 DESCRIPCIÓN:")
    print(f"   {descripcion_detallada}\n")
    
    asunto = f"🚨 {info_nivel['nombre']} - {tipo_evento} - {timestamp}"
    
    cuerpo = f"""
═══════════════════════════════════════════════════════════════
              ALERTA AUTOMÁTICA DE CRISIS
              TECHSECURE SOLUTIONS S.A.
═══════════════════════════════════════════════════════════════

NIVEL DE CRISIS: {nivel_crisis}
CLASIFICACIÓN: {info_nivel['nombre']}
COLOR: {info_nivel['color']}

TIPO DE EVENTO:
{tipo_evento}

DESCRIPCIÓN DETALLADA:
{descripcion_detallada}

TIMESTAMP DE ACTIVACIÓN:
{timestamp}

═══════════════════════════════════════════════════════════════
ACCIONES REQUERIDAS - INMEDIATAS
═══════════════════════════════════════════════════════════════

1. ACTIVAR COMITÉ DE CRISIS
   Miembros convocados:
   {chr(10).join(['   • ' + m for m in info_nivel['comite']])}

2. EJECUTAR PLAN DE CONTINUIDAD
   • Verificar estado de sistemas críticos
   • Activar protocolos de respaldo
   • Iniciar procedimientos DR si aplica

3. COMUNICACIÓN
   • Mantener línea abierta entre todos los miembros
   • Reportar cada 30 minutos hasta resolución
   • No comunicar externamente sin autorización

4. DOCUMENTACIÓN
   • Registrar todas las acciones tomadas
   • Mantener log de decisiones del comité
   • Preparar reporte post-incidente

═══════════════════════════════════════════════════════════════
SLA DE ACTIVACIÓN: {info_nivel['sla_activacion']}
═══════════════════════════════════════════════════════════════

CANALES DE NOTIFICACIÓN ACTIVADOS:
{chr(10).join(['• ' + c for c in info_nivel['canales']])}

═══════════════════════════════════════════════════════════════

CONTACTOS DE EMERGENCIA:
• Centro de Operaciones: +502 2XXX-XXXX
• Línea Directa CISO: +502 5XXX-XXXX
• Email Crisis: crisis@techsecure.com
• Slack: #crisis-management

═══════════════════════════════════════════════════════════════
ESTE ES UN MENSAJE AUTOMÁTICO GENERADO POR EL SISTEMA
Para confirmar recepción, responder a: crisis@techsecure.com
═══════════════════════════════════════════════════════════════
    """
    
    destinatarios = [f"{miembro}@techsecure.com" for miembro in info_nivel['comite']]
    simular_envio_email(destinatarios, asunto, cuerpo)
    
    alerta_data = {
        "timestamp": timestamp,
        "nivel": nivel_crisis,
        "tipo_evento": tipo_evento,
        "descripcion": descripcion_detallada,
        "comite_convocado": info_nivel['comite'],
        "canales": info_nivel['canales']
    }
    
    alertas = []
    if os.path.isfile(ARCHIVO_ALERTAS):
        with open(ARCHIVO_ALERTAS, 'r', encoding='utf-8') as f:
            try:
                alertas = json.load(f)
            except:
                alertas = []
    
    alertas.append(alerta_data)
    
    with open(ARCHIVO_ALERTAS, 'w', encoding='utf-8') as f:
        json.dump(alertas, f, indent=2, ensure_ascii=False)
    
    with open(ARCHIVO_LOG, 'a', encoding='utf-8') as f:
        f.write(f"\n{'='*70}\n")
        f.write(f"ALERTA DE CRISIS - {timestamp}\n")
        f.write(f"{'='*70}\n")
        f.write(f"Nivel: {nivel_crisis}\n")
        f.write(f"Evento: {tipo_evento}\n")
        f.write(f"Descripción: {descripcion_detallada}\n")
        f.write(f"Comité: {', '.join(info_nivel['comite'])}\n")
        f.write(f"{'='*70}\n")
    
    print(f"\n✅ Alerta registrada en: {ARCHIVO_ALERTAS}")
    print(f"📝 Log actualizado en: {ARCHIVO_LOG}\n")
    
    return alerta_data


def simular_casos_crisis():
    """Simula diferentes escenarios de crisis"""
    
    print(f"\n{'='*70}")
    print(" SIMULACIÓN DE CASOS DE CRISIS")
    print(f"{'='*70}\n")
    
    print("Seleccione un escenario para simular:\n")
    
    casos = [
        {
            "nombre": "Ataque de Ransomware al Data Center",
            "tipo": "Ciberataque Masivo",
            "nivel": "NIVEL_1_CRÍTICO",
            "descripcion": "Detección de ransomware LockBit 3.0 en servidores de producción. "
                          "Cifrado en progreso de bases de datos críticas. "
                          "Sistemas SOC 24/7 comprometidos. "
                          "Demanda de rescate de 500 BTC detectada."
        },
        {
            "nombre": "Incendio en Sala de Servidores",
            "tipo": "Desastre Natural (Terremoto/Incendio)",
            "nivel": "NIVEL_1_CRÍTICO",
            "descripcion": "Incendio confirmado en sala de servidores del Data Center principal. "
                          "Sistema de supresión activado. "
                          "Personal evacuado. "
                          "Se requiere activación de sitio DR en San Salvador."
        },
        {
            "nombre": "Falla Masiva de Infraestructura",
            "tipo": "Caída Total de Sistemas",
            "nivel": "NIVEL_2_ALTO",
            "descripcion": "Caída simultánea de múltiples sistemas críticos. "
                          "SOC operativo pero sin acceso a herramientas de monitoreo. "
                          "45 clientes reportando interrupción de servicio."
        },
        {
            "nombre": "Brecha de Datos Confirmada",
            "tipo": "Fuga Masiva de Información",
            "nivel": "NIVEL_1_CRÍTICO",
            "descripcion": "Exfiltración de 2.5GB de datos de clientes detectada. "
                          "Información sensible de 12 empresas financieras comprometida. "
                          "Obligación legal de notificar en 72 horas."
        },
        {
            "nombre": "Pérdida de Conectividad Crítica",
            "tipo": "Pérdida de Conectividad Total",
            "nivel": "NIVEL_2_ALTO",
            "descripcion": "Ambos ISPs principales sin servicio. "
                          "Enlaces redundantes no conmutaron automáticamente. "
                          "SOC 24/7 sin conectividad a internet."
        }
    ]
    
    for i, caso in enumerate(casos, 1):
        print(f"{i}. {caso['nombre']}")
        print(f"   Nivel: {caso['nivel']}")
        print(f"   Tipo: {caso['tipo']}\n")
    
    seleccion = input("Seleccione un caso [1-5] o Enter para cancelar: ").strip()
    
    if seleccion.isdigit() and 1 <= int(seleccion) <= len(casos):
        caso = casos[int(seleccion) - 1]
        print(f"\n🎬 Simulando: {caso['nombre']}\n")
        generar_alerta_crisis(caso['tipo'], caso['nivel'], caso['descripcion'])
    else:
        print("❌ Simulación cancelada")


def ver_historial():
    """Muestra historial de alertas de crisis"""
    
    if not os.path.isfile(ARCHIVO_ALERTAS):
        print("\n✅ No hay alertas de crisis registradas")
        return
    
    with open(ARCHIVO_ALERTAS, 'r', encoding='utf-8') as f:
        try:
            alertas = json.load(f)
        except:
            print("❌ Error leyendo historial")
            return
    
    print(f"\n{'='*70}")
    print(f" HISTORIAL DE ALERTAS DE CRISIS ({len(alertas)} total)")
    print(f"{'='*70}\n")
    
    for i, alerta in enumerate(reversed(alertas), 1):
        print(f"{i}. {alerta['timestamp']} - {alerta['nivel']}")
        print(f"   Evento: {alerta['tipo_evento']}")
        print(f"   Descripción: {alerta['descripcion'][:60]}...")
        print(f"   Comité: {', '.join(alerta['comite_convocado'])}\n")


def mostrar_informacion():
    """Muestra información sobre el sistema de crisis"""
    
    print(f"\n{'='*70}")
    print(" INFORMACIÓN DEL SISTEMA DE GESTIÓN DE CRISIS")
    print(f"{'='*70}\n")
    
    print("📊 NIVELES DE CRISIS DEFINIDOS:\n")
    
    for nivel_key, info in NIVELES_CRISIS.items():
        print(f"🔹 {nivel_key}")
        print(f"   Nombre: {info['nombre']}")
        print(f"   Color: {info['color']}")
        print(f"   SLA Activación: {info['sla_activacion']}")
        print(f"   Comité: {', '.join(info['comite'])}")
        print(f"   Canales: {', '.join(info['canales'])}\n")
    
    print("📋 TIPOS DE EVENTOS SOPORTADOS:\n")
    for i, evento in enumerate(TIPOS_EVENTO, 1):
        print(f"   {i}. {evento}")
    
    print(f"\n{'='*70}\n")


def menu():
    """Menú interactivo"""
    
    while True:
        print(f"\n{'='*70}")
        print(" MENÚ - GESTIÓN DE CRISIS")
        print(f"{'='*70}")
        print("1. Simular casos de crisis predefinidos")
        print("2. Crear alerta de crisis personalizada")
        print("3. Ver historial de alertas")
        print("4. Información del sistema")
        print("5. Salir")
        print(f"{'='*70}")
        
        opcion = input("\nSeleccione una opción [1-5]: ").strip()
        
        if opcion == "1":
            simular_casos_crisis()
        
        elif opcion == "2":
            print("\n--- CREAR ALERTA PERSONALIZADA ---\n")
            
            print("Tipos de evento:")
            for i, evento in enumerate(TIPOS_EVENTO, 1):
                print(f"  {i}. {evento}")
            
            evento_idx = input("\nSeleccione tipo [1-10]: ").strip()
            try:
                tipo_evento = TIPOS_EVENTO[int(evento_idx) - 1]
            except:
                print("❌ Tipo inválido")
                continue
            
            print("\nNiveles de crisis:")
            niveles = list(NIVELES_CRISIS.keys())
            for i, nivel in enumerate(niveles, 1):
                print(f"  {i}. {nivel}")
            
            nivel_idx = input("\nSeleccione nivel [1-3]: ").strip()
            try:
                nivel_crisis = niveles[int(nivel_idx) - 1]
            except:
                print("❌ Nivel inválido")
                continue
            
            descripcion = input("\nDescripción del evento: ").strip()
            
            if descripcion:
                generar_alerta_crisis(tipo_evento, nivel_crisis, descripcion)
            else:
                print("❌ Descripción requerida")
        
        elif opcion == "3":
            ver_historial()
        
        elif opcion == "4":
            mostrar_informacion()
        
        elif opcion == "5":
            print("\n👋 Cerrando sistema de gestión de crisis...")
            break
        
        else:
            print("\n❌ Opción inválida")


if __name__ == "__main__":
    print("\n🆘 SISTEMA DE ALERTAS DE CRISIS")
    print("   Activación automática del comité de crisis ante eventos críticos")
    print("   Integrado con BCP/DRP y planes de comunicación\n")
    
    print("⚠️  NOTA IMPORTANTE:")
    print("   Este es un sistema de SIMULACIÓN para fines educativos.")
    print("   En producción requeriría configuración SMTP real.\n")
    
    try:
        menu()
        print(f"\n✅ Sistema cerrado")
        print(f"📧 Alertas registradas en: {ARCHIVO_ALERTAS}")
        print(f"📝 Log en: {ARCHIVO_LOG}")
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrumpido")