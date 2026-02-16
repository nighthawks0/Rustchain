<div align="center">

# 🧱 RustChain: Blockchain de Prueba de Antigüedad (Proof-of-Antiquity)

[![CI](https://github.com/Scottcjn/Rustchain/actions/workflows/ci.yml/badge.svg)](https://github.com/Scottcjn/Rustchain/actions/workflows/ci.yml)
[![Licencia](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![PowerPC](https://img.shields.io/badge/PowerPC-G3%2FG4%2FG5-orange)](https://github.com/Scottcjn/Rustchain)
[![Blockchain](https://img.shields.io/badge/Consensus-Proof--of--Antiquity-green)](https://github.com/Scottcjn/Rustchain)
[![Python](https://img.shields.io/badge/Python-3.x-yellow)](https://python.org)
[![Red](https://img.shields.io/badge/Nodes-3%20Active-brightgreen)](https://rustchain.org/explorer)
[![Visto en BoTTube](https://bottube.ai/badge/seen-on-bottube.svg)](https://bottube.ai)

**La primera blockchain que recompensa el hardware antiguo por ser viejo, no rápido.**

*Tu PowerPC G4 gana más que un Threadripper moderno. Ese es el punto.*

[Sitio Web](https://rustchain.org) • [Explorador en Vivo](https://rustchain.org/explorer) • [Intercambiar wRTC](https://raydium.io/swap/?inputMint=sol&outputMint=12TAdKXxcGf6oCv4rqDz2NkgxjyHq6HQKoxKZYGf5i4X) • [DexScreener](https://dexscreener.com/solana/8CF2Q8nSCxRacDShbtF86XTSrYjueBMKmfdR3MLdnYzb) • [Inicio Rápido wRTC](docs/wrtc.md) • [Tutorial wRTC](docs/WRTC_ONBOARDING_TUTORIAL.md) • [Ref Grokipedia](https://grokipedia.com/search?q=RustChain) • [Whitepaper](docs/RustChain_Whitepaper_Flameholder_v0.97-1.pdf) • [Inicio Rápido](#-inicio-rápido) • [Cómo Funciona](#-cómo-funciona-la-prueba-de-antigüedad)

</div>

---

## 🪙 wRTC en Solana

El Token de RustChain (RTC) ahora está disponible como **wRTC** en Solana a través del Puente BoTTube:

| Recurso | Enlace |
|----------|------|
| **Intercambiar wRTC** | [Raydium DEX](https://raydium.io/swap/?inputMint=sol&outputMint=12TAdKXxcGf6oCv4rqDz2NkgxjyHq6HQKoxKZYGf5i4X) |
| **Gráfico de Precios** | [DexScreener](https://dexscreener.com/solana/8CF2Q8nSCxRacDShbtF86XTSrYjueBMKmfdR3MLdnYzb) |
| **Puente RTC ↔ wRTC** | [BoTTube Bridge](https://bottube.ai/bridge) |
| **Guía de Inicio Rápido** | [Inicio Rápido wRTC (Comprar, Puente, Seguridad)](docs/wrtc.md) |
| **Tutorial de Integración** | [Guía de Seguridad del Puente y Swap wRTC](docs/WRTC_ONBOARDING_TUTORIAL.md) |
| **Referencia Externa** | [Búsqueda en Grokipedia: RustChain](https://grokipedia.com/search?q=RustChain) |
| **Mint del Token** | `12TAdKXxcGf6oCv4rqDz2NkgxjyHq6HQKoxKZYGf5i4X` |

---

## 📄 Publicaciones Académicas

| Paper | DOI | Tema |
|-------|-----|-------|
| **RustChain: Una CPU, Un Voto** | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18623592.svg)](https://doi.org/10.5281/zenodo.18623592) | Consenso de Prueba de Antigüedad, huella digital de hardware |
| **Colapso de Permutación No-biyuntiva** | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18623920.svg)](https://doi.org/10.5281/zenodo.18623920) | AltiVec vec_perm para atención LLM (ventaja 27-96x) |
| **Entropía de Hardware PSE** | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18623922.svg)](https://doi.org/10.5281/zenodo.18623922) | Entropía POWER8 mftb para divergencia conductual |
| **Traducción de Prompts Neuromórfica** | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18623594.svg)](https://doi.org/10.5281/zenodo.18623594) | Prompting emocional para ganancias del 20% en difusión de video |
| **Cofres RAM** | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18321905.svg)](https://doi.org/10.5281/zenodo.18321905) | Banca de pesos distribuida NUMA para inferencia LLM |

---

## 🎯 Qué Hace Diferente a RustChain

| PoW Tradicional | Prueba de Antigüedad (Proof-of-Antiquity) |
|----------------|-------------------|
| Recompensa el hardware más rápido | Recompensa el hardware más antiguo |
| Nuevo = Mejor | Viejo = Mejor |
| Consumo de energía derrochador | Preserva la historia de la computación |
| Carrera hacia el fondo | Recompensa la preservación digital |

**Principio Central**: El hardware vintage auténtico que ha sobrevivido décadas merece reconocimiento. RustChain pone la minería patas arriba.

## ⚡ Inicio Rápido

### Instalación en Una Línea (Recomendado)
```bash
curl -sSL https://raw.githubusercontent.com/Scottcjn/Rustchain/main/install-miner.sh | bash
```

El instalador:
- ✅ Auto-detecta tu plataforma (Linux/macOS, x86_64/ARM/PowerPC)
- ✅ Crea un entorno virtual Python aislado (sin contaminación del sistema)
- ✅ Descarga el minero correcto para tu hardware
- ✅ Configura el inicio automático al arrancar (systemd/launchd)
- ✅ Proporciona una desinstalación fácil

### Instalación con Opciones

**Instalar con una billetera específica:**
```bash
curl -sSL https://raw.githubusercontent.com/Scottcjn/Rustchain/main/install-miner.sh | bash -s -- --wallet mi-billetera-minera
```

**Desinstalar:**
```bash
curl -sSL https://raw.githubusercontent.com/Scottcjn/Rustchain/main/install-miner.sh | bash -s -- --uninstall
```

### Plataformas Soportadas
- ✅ Ubuntu 20.04+, Debian 11+, Fedora 38+ (x86_64, ppc64le)
- ✅ macOS 12+ (Intel, Apple Silicon, PowerPC)
- ✅ Sistemas IBM POWER8

### Después de la Instalación

**Verificar el saldo de tu billetera:**
```bash
# Nota: Usando flags -sk porque el nodo puede usar un certificado SSL autofirmado
curl -sk "https://50.28.86.131/wallet/balance?miner_id=NOMBRE_DE_TU_BILLETERA"
```

**Listar mineros activos:**
```bash
curl -sk https://50.28.86.131/api/miners
```

**Verificar salud del nodo:**
```bash
curl -sk https://50.28.86.131/health
```

**Obtener época actual:**
```bash
curl -sk https://50.28.86.131/epoch
```

**Gestionar el servicio minero:**

*Linux (systemd):*
```bash
systemctl --user status rustchain-miner    # Verificar estado
systemctl --user stop rustchain-miner      # Detener minería
systemctl --user start rustchain-miner     # Iniciar minería
journalctl --user -u rustchain-miner -f    # Ver logs
```

*macOS (launchd):*
```bash
launchctl list | grep rustchain            # Verificar estado
launchctl stop com.rustchain.miner         # Detener minería
launchctl start com.rustchain.miner        # Iniciar minería
tail -f ~/.rustchain/miner.log             # Ver logs
```

### Instalación Manual
```bash
git clone https://github.com/Scottcjn/Rustchain.git
cd Rustchain
pip install -r requirements.txt
python3 rustchain_universal_miner.py --wallet NOMBRE_DE_TU_BILLETERA
```

## 💰 Tablero de Recompensas (Bounties)

¡Gana **RTC** contribuyendo al ecosistema de RustChain!

| Bounty | Recompensa | Enlace |
|--------|--------|------|
| **Primera Contribución Real** | 10 RTC | [#48](https://github.com/Scottcjn/Rustchain/issues/48) |
| **Página de Estado de la Red** | 25 RTC | [#161](https://github.com/Scottcjn/Rustchain/issues/161) |
| **Cazador de Agentes AI** | 200 RTC | [Agent Bounty #34](https://github.com/Scottcjn/rustchain-bounties/issues/34) |

---

## 💰 Multiplicadores de Antigüedad

La edad de tu hardware determina tus recompensas de minería:

| Hardware | Era | Multiplicador | Ejemplo de Ganancias |
|----------|-----|------------|------------------|
| **PowerPC G4** | 1999-2005 | **2.5×** | 0.30 RTC/época |
| **PowerPC G5** | 2003-2006 | **2.0×** | 0.24 RTC/época |
| **PowerPC G3** | 1997-2003 | **1.8×** | 0.21 RTC/época |
| **IBM POWER8** | 2014 | **1.5×** | 0.18 RTC/época |
| **Pentium 4** | 2000-2008 | **1.5×** | 0.18 RTC/época |
| **Core 2 Duo** | 2006-2011 | **1.3×** | 0.16 RTC/época |
| **Apple Silicon** | 2020+ | **1.2×** | 0.14 RTC/época |
| **Modern x86_64** | Actual | **1.0×** | 0.12 RTC/época |

*Los multiplicadores decaen con el tiempo (15%/año) para prevenir ventajas permanentes.*

## 🔧 Cómo Funciona la Prueba de Antigüedad

### 1. Huella Digital de Hardware (RIP-PoA)

Cada minero debe probar que su hardware es real, no emulado:

```
┌─────────────────────────────────────────────────────────────┐
│                   6 Verificaciones de Hardware              │
├─────────────────────────────────────────────────────────────┤
│ 1. Desviación de Reloj y Oscilador ← Patrón de envejecimiento del silicio │
│ 2. Huella de Tiempo de Caché       ← Tono de latencia L1/L2/L3 │
│ 3. Identidad de Unidad SIMD        ← Sesgo AltiVec/SSE/NEON  │
│ 4. Entropía de Deriva Térmica      ← Las curvas de calor son únicas │
│ 5. Jitter de Ruta de Instrucción   ← Mapa de jitter microarq │
│ 6. Verificaciones Anti-Emulación   ← Detecta VMs/emuladores  │
└─────────────────────────────────────────────────────────────┘
```

**Por qué importa**: Una VM SheepShaver fingiendo ser un Mac G4 fallará estas pruebas. El silicio vintage real tiene patrones de envejecimiento únicos que no pueden falsificarse.

### 2. 1 CPU = 1 Voto (RIP-200)

A diferencia de PoW donde poder de hash = votos, RustChain usa **consenso round-robin**:

- Cada dispositivo de hardware único obtiene exactamente 1 voto por época
- Las recompensas se dividen equitativamente entre todos los votantes, luego se multiplican por la antigüedad
- Sin ventaja por ejecutar múltiples hilos o CPUs más rápidas

### 3. Recompensas Basadas en Épocas

```
Duración de Época: 10 minutos (600 segundos)
Pool de Recompensa Base: 1.5 RTC por época
Distribución: División igualitaria × multiplicador de antigüedad
```

**Ejemplo con 5 mineros:**
```
G4 Mac (2.5×):     0.30 RTC  ████████████████████
G5 Mac (2.0×):     0.24 RTC  ████████████████
Modern PC (1.0×):  0.12 RTC  ████████
Modern PC (1.0×):  0.12 RTC  ████████
Modern PC (1.0×):  0.12 RTC  ████████
                   ─────────
Total:             0.90 RTC (+ 0.60 RTC devuelto al pool)
```

## 🌐 Arquitectura de Red

### Nodos en Vivo (3 Activos)

| Nodo | Ubicación | Rol | Estado |
|------|----------|------|--------|
| **Nodo 1** | 50.28.86.131 | Primario + Explorador | ✅ Activo |
| **Nodo 2** | 50.28.86.153 | Ancla Ergo | ✅ Activo |
| **Nodo 3** | 76.8.228.245 | Externo (Comunidad) | ✅ Activo |

### Anclaje a Blockchain Ergo

RustChain se ancla periódicamente a la blockchain Ergo para inmutabilidad:

```
Época RustChain → Hash de Compromiso → Transacción Ergo (registro R4)
```

Esto proporciona prueba criptográfica de que el estado de RustChain existió en un momento específico.

## 📊 Endpoints API

```bash
# Verificar salud de la red
curl -sk https://50.28.86.131/health

# Obtener época actual
curl -sk https://50.28.86.131/epoch

# Listar mineros activos
curl -sk https://50.28.86.131/api/miners

# Verificar saldo de billetera
curl -sk "https://50.28.86.131/wallet/balance?miner_id=TU_BILLETERA"

# Explorador de bloques (navegador web)
open https://rustchain.org/explorer
```

## 🖥️ Plataformas Soportadas

| Plataforma | Arquitectura | Estado | Notas |
|----------|--------------|--------|-------|
| **Mac OS X Tiger** | PowerPC G4/G5 | ✅ Soporte Total | Minero compatible con Python 2.5 |
| **Mac OS X Leopard** | PowerPC G4/G5 | ✅ Soporte Total | Recomendado para Macs vintage |
| **Ubuntu Linux** | ppc64le/POWER8 | ✅ Soporte Total | Mejor rendimiento |
| **Ubuntu Linux** | x86_64 | ✅ Soporte Total | Minero estándar |
| **macOS Sonoma** | Apple Silicon | ✅ Soporte Total | Chips M1/M2/M3 |
| **Windows 10/11** | x86_64 | ✅ Soporte Total | Python 3.8+ |
| **DOS** | 8086/286/386 | 🔧 Experimental | Solo recompensas de insignia |

## 🏅 Sistema de Insignias NFT

Gana insignias conmemorativas por hitos de minería:

| Insignia | Requisito | Rareza |
|-------|-------------|--------|
| 🔥 **Bondi G3 Flamekeeper** | Minar en PowerPC G3 | Rara |
| ⚡ **QuickBasic Listener** | Minar desde máquina DOS | Legendaria |
| 🛠️ **DOS WiFi Alchemist** | Red en máquina DOS | Mítica |
| 🏛️ **Pantheon Pioneer** | Primeros 100 mineros | Limitada |

## 🔒 Modelo de Seguridad

### Detección Anti-VM
Las VMs son detectadas y reciben **1 milmillonésima** de las recompensas normales:
```
Mac G4 Real:    Multiplicador 2.5×  = 0.30 RTC/época
G4 Emulado:     0.0000000025×       = 0.0000000003 RTC/época
```

### Vinculación de Hardware
Cada huella digital de hardware está vinculada a una billetera. Previene:
- Múltiples billeteras en el mismo hardware
- Suplantación de hardware
- Ataques Sybil

## 📁 Estructura del Repositorio

```
Rustchain/
├── rustchain_universal_miner.py    # Minero principal (todas las plataformas)
├── rustchain_v2_integrated.py      # Implementación de nodo completo
├── fingerprint_checks.py           # Verificación de hardware
├── install.sh                      # Instalador de una línea
├── docs/
│   ├── RustChain_Whitepaper_*.pdf  # Whitepaper técnico
│   └── chain_architecture.md       # Documentos de arquitectura
├── tools/
│   └── validator_core.py           # Validación de bloques
└── nfts/                           # Definiciones de insignias
```

## ✅ Código Abierto Certificado por Beacon (BCOS)

RustChain acepta PRs asistidos por IA, pero requerimos *evidencia* y *revisión* para que los mantenedores no se ahoguen en generación de código de baja calidad.

Lee el borrador de especificación:
- `docs/BEACON_CERTIFIED_OPEN_SOURCE.md`

## 🔗 Proyectos Relacionados y Enlaces

| Recurso | Enlace |
|---------|------|
| **Sitio Web** | [rustchain.org](https://rustchain.org) |
| **Explorador de Bloques** | [rustchain.org/explorer](https://rustchain.org/explorer) |
| **Intercambiar wRTC (Raydium)** | [Raydium DEX](https://raydium.io/swap/?inputMint=sol&outputMint=12TAdKXxcGf6oCv4rqDz2NkgxjyHq6HQKoxKZYGf5i4X) |
| **Gráfico de Precios** | [DexScreener](https://dexscreener.com/solana/8CF2Q8nSCxRacDShbtF86XTSrYjueBMKmfdR3MLdnYzb) |
| **Puente RTC ↔ wRTC** | [BoTTube Bridge](https://bottube.ai/bridge) |
| **Mint del Token wRTC** | `12TAdKXxcGf6oCv4rqDz2NkgxjyHq6HQKoxKZYGf5i4X` |
| **BoTTube** | [bottube.ai](https://bottube.ai) - Plataforma de video AI |
| **Moltbook** | [moltbook.com](https://moltbook.com) - Red social AI |
| [nvidia-power8-patches](https://github.com/Scottcjn/nvidia-power8-patches) | Drivers NVIDIA para POWER8 |
| [llama-cpp-power8](https://github.com/Scottcjn/llama-cpp-power8) | Inferencia LLM en POWER8 |
| [ppc-compilers](https://github.com/Scottcjn/ppc-compilers) | Compiladores modernos para Macs vintage |

## 📝 Artículos

- [Proof of Antiquity: A Blockchain That Rewards Vintage Hardware](https://dev.to/scottcjn/proof-of-antiquity-a-blockchain-that-rewards-vintage-hardware-4ii3) - Dev.to
- [I Run LLMs on a 768GB IBM POWER8 Server](https://dev.to/scottcjn/i-run-llms-on-a-768gb-ibm-power8-server-and-its-faster-than-you-think-1o) - Dev.to

## 🙏 Atribución

**Un año de desarrollo, hardware vintage real, facturas de electricidad y un laboratorio dedicado entraron en esto.**

Si usas RustChain:
- ⭐ **Dale estrella a este repo** - Ayuda a otros a encontrarlo
- 📝 **Da crédito en tu proyecto** - Mantén la atribución
- 🔗 **Enlaza de vuelta** - Comparte el amor

```
RustChain - Proof of Antiquity by Scott (Scottcjn)
https://github.com/Scottcjn/Rustchain
```

## 📜 Licencia

Licencia MIT - Libre de usar, pero por favor mantén el aviso de copyright y la atribución.

---

<div align="center">

**Hecho con ⚡ por [Elyan Labs](https://elyanlabs.ai)**

*"Tu hardware vintage gana recompensas. Haz que la minería tenga sentido de nuevo."*

**Cajas DOS, PowerPC G4s, máquinas Win95 - todas tienen valor. RustChain lo prueba.**

</div>
