# Business Continuity Planning - Academic Project

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![University](https://img.shields.io/badge/University-UMG-red.svg)](https://www.umg.edu.gt/)

> **Sistema integral de Planificación para la Continuidad del Negocio**  
> Proyecto académico para el curso de Planificación para la Continuidad del Negocio  
> Universidad Mariano Gálvez de Guatemala - Maestría en Seguridad de la Información

---

## 📋 Descripción del Proyecto

Este repositorio contiene el desarrollo completo de un plan de continuidad del negocio para **TechSecure Solutions**, una empresa ficticia especializada en servicios de ciberseguridad. El proyecto integra aspectos críticos de seguridad física, ciberseguridad, continuidad de negocio y recuperación ante desastres.

### 🏢 Caso de Estudio: TechSecure Solutions
- **Giro:** Servicios de Ciberseguridad Gestionados
- **Servicios principales:** SOC 24/7, Respuesta a Incidentes, Monitoreo de Seguridad
- **Personal:** 50 empleados
- **Infraestructura crítica:** Data Center, Centro de Operaciones de Seguridad (SOC)

---

## 🎯 Temas Desarrollados

### 1. 🔐 CYBERSECURITY MANAGEMENT
- ✅ 3 riesgos cibernéticos críticos identificados
- ✅ Controles preventivos y correctivos propuestos
- ✅ Script de escaneo de vulnerabilidades (Nmap + Python)
- ✅ Análisis de resultados y relación con continuidad

**Herramientas:**
- `1_cybersecurity_management.py` - Scanner automatizado de vulnerabilidades

### 2. 📊 BUSINESS CONTINUITY
- ✅ Mapa de procesos críticos de TechSecure Solutions
- ✅ Análisis de Impacto al Negocio (BIA) completo
- ✅ Definición de RTO y RPO por proceso
- ✅ Script de priorización de procesos (Python + Pandas)
- ✅ Estrategias de continuidad propuestas

**Herramientas:**
- `2_business_continuity.py` - Sistema de priorización basado en RTO/RPO/Impacto

### 3. 🏛️ PHYSICAL SECURITY MANAGEMENT
- ✅ Plan de seguridad física para oficinas y data center
- ✅ Controles de acceso diseñados
- ✅ Sistemas de vigilancia propuestos
- ✅ Planes de emergencia elaborados
- ✅ Script de registro de accesos (CSV + Python)

**Herramientas:**
- `3_physical_security_management.py` - Sistema de control de acceso físico con auditoría

### 4. 💾 IT DISASTER RECOVERY
- ✅ Plan de recuperación de sistemas críticos
- ✅ Estrategia de backups 3-2-1
- ✅ Diseño de redundancia de infraestructura
- ✅ Script de backup automático (Python)
- ✅ Procedimientos de pruebas de restauración

**Herramientas:**
- `4_it_disaster_recovery.py` - Sistema de respaldo automático con política de retención

---

## 🚀 Instalación y Uso

### Requisitos Previos
```bash
# Python 3.x
python3 --version

# Pip (gestor de paquetes)
pip3 --version
```

### Instalación de Dependencias
```bash
# Clonar el repositorio
git clone https://github.com/doclaag/business-continuity-planning.git
cd business-continuity-planning

# Opción 1: Instalar con apt (Ubuntu/Debian) 
sudo apt update
sudo apt install python3-nmap python3-pandas

# Opción 2: Instalar con pip
pip install -r requirements.txt

# Instalar nmap (requerido para el scanner de vulnerabilidades)
sudo apt install nmap  # Linux/Ubuntu
brew install nmap      # macOS
# Windows: Descargar desde https://nmap.org/download.html
```

### Verificar Instalación
```bash
# Verificar que las librerías están instaladas
python3 -c "import nmap; print('python-nmap OK')"
python3 -c "import pandas; print('pandas OK')"
python3 -c "import json; print('json OK')"
```