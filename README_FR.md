<div align="center">

# 🧱 RustChain: Blockchain à Preuve d'Antiquité (Proof-of-Antiquity)

[![CI](https://github.com/Scottcjn/Rustchain/actions/workflows/ci.yml/badge.svg)](https://github.com/Scottcjn/Rustchain/actions/workflows/ci.yml)
[![Licence](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![PowerPC](https://img.shields.io/badge/PowerPC-G3%2FG4%2FG5-orange)](https://github.com/Scottcjn/Rustchain)
[![Blockchain](https://img.shields.io/badge/Consensus-Proof--of--Antiquity-green)](https://github.com/Scottcjn/Rustchain)
[![Python](https://img.shields.io/badge/Python-3.x-yellow)](https://python.org)
[![Réseau](https://img.shields.io/badge/Nodes-3%20Active-brightgreen)](https://rustchain.org/explorer)
[![Vu sur BoTTube](https://bottube.ai/badge/seen-on-bottube.svg)](https://bottube.ai)

**La première blockchain qui récompense le matériel vintage pour son ancienneté, pas sa vitesse.**

*Votre PowerPC G4 gagne plus qu'un Threadripper moderne. C'est le but.*

[Site Web](https://rustchain.org) • [Explorateur en Direct](https://rustchain.org/explorer) • [Échanger wRTC](https://raydium.io/swap/?inputMint=sol&outputMint=12TAdKXxcGf6oCv4rqDz2NkgxjyHq6HQKoxKZYGf5i4X) • [DexScreener](https://dexscreener.com/solana/8CF2Q8nSCxRacDShbtF86XTSrYjueBMKmfdR3MLdnYzb) • [Démarrage Rapide wRTC](docs/wrtc.md) • [Tutoriel wRTC](docs/WRTC_ONBOARDING_TUTORIAL.md) • [Réf Grokipedia](https://grokipedia.com/search?q=RustChain) • [Livre Blanc](docs/RustChain_Whitepaper_Flameholder_v0.97-1.pdf) • [Démarrage Rapide](#-démarrage-rapide) • [Comment ça Marche](#-comment-fonctionne-la-preuve-dantiquité)

</div>

---

## 🪙 wRTC sur Solana

Le Jeton RustChain (RTC) est maintenant disponible en tant que **wRTC** sur Solana via le Pont BoTTube:

| Ressource | Lien |
|-----------|------|
| **Échanger wRTC** | [Raydium DEX](https://raydium.io/swap/?inputMint=sol&outputMint=12TAdKXxcGf6oCv4rqDz2NkgxjyHq6HQKoxKZYGf5i4X) |
| **Graphique des Prix** | [DexScreener](https://dexscreener.com/solana/8CF2Q8nSCxRacDShbtF86XTSrYjueBMKmfdR3MLdnYzb) |
| **Pont RTC ↔ wRTC** | [BoTTube Bridge](https://bottube.ai/bridge) |
| **Guide de Démarrage** | [Démarrage Rapide wRTC (Achat, Pont, Sécurité)](docs/wrtc.md) |
| **Tutoriel d'Intégration** | [Guide de Sécurité Pont et Swap wRTC](docs/WRTC_ONBOARDING_TUTORIAL.md) |
| **Référence Externe** | [Recherche Grokipedia: RustChain](https://grokipedia.com/search?q=RustChain) |
| **Mint du Jeton** | `12TAdKXxcGf6oCv4rqDz2NkgxjyHq6HQKoxKZYGf5i4X` |

---

## 📄 Publications Académiques

| Papier | DOI | Sujet |
|--------|-----|-------|
| **RustChain: One CPU, One Vote** | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18623592.svg)](https://doi.org/10.5281/zenodo.18623592) | Consensus Preuve d'Antiquité, empreinte matérielle |
| **Non-Bijunctive Permutation Collapse** | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18623920.svg)](https://doi.org/10.5281/zenodo.18623920) | AltiVec vec_perm pour attention LLM (avantage 27-96x) |
| **PSE Hardware Entropy** | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18623922.svg)](https://doi.org/10.5281/zenodo.18623922) | Entropie POWER8 mftb pour divergence comportementale |
| **Neuromorphic Prompt Translation** | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18623594.svg)](https://doi.org/10.5281/zenodo.18623594) | Prompting émotionnel pour gains de 20% en diffusion vidéo |
| **RAM Coffers** | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18321905.svg)](https://doi.org/10.5281/zenodo.18321905) | Banque de poids distribuée NUMA pour inférence LLM |

---

## 🎯 Ce Qui Rend RustChain Différent

| PoW Traditionnel | Preuve d'Antiquité (Proof-of-Antiquity) |
|------------------|-----------------------------------------|
| Récompense le matériel le plus rapide | Récompense le matériel le plus ancien |
| Nouveau = Meilleur | Vieux = Meilleur |
| Consommation d'énergie gaspilleuse | Préserve l'histoire de l'informatique |
| Course vers le bas | Récompense la préservation numérique |

**Principe Central**: Le matériel vintage authentique qui a survécu des décennies mérite reconnaissance. RustChain renverse le minage.

## ⚡ Démarrage Rapide

### Installation en Une Ligne (Recommandé)
```bash
curl -sSL https://raw.githubusercontent.com/Scottcjn/Rustchain/main/install-miner.sh | bash
```

L'installateur:
- ✅ Détecte auto votre plateforme (Linux/macOS, x86_64/ARM/PowerPC)
- ✅ Crée un environnement virtuel Python isolé (pas de pollution système)
- ✅ Télécharge le bon mineur pour votre matériel
- ✅ Configure le démarrage auto au boot (systemd/launchd)
- ✅ Fournit une désinstallation facile

### Installation avec Options

**Installer avec un portefeuille spécifique:**
```bash
curl -sSL https://raw.githubusercontent.com/Scottcjn/Rustchain/main/install-miner.sh | bash -s -- --wallet mon-portefeuille-mineur
```

**Désinstaller:**
```bash
curl -sSL https://raw.githubusercontent.com/Scottcjn/Rustchain/main/install-miner.sh | bash -s -- --uninstall
```

### Plateformes Supportées
- ✅ Ubuntu 20.04+, Debian 11+, Fedora 38+ (x86_64, ppc64le)
- ✅ macOS 12+ (Intel, Apple Silicon, PowerPC)
- ✅ Systèmes IBM POWER8

### Après l'Installation

**Vérifier le solde de votre portefeuille:**
```bash
# Note: Utilisation des flags -sk car le nœud peut utiliser un certificat SSL auto-signé
curl -sk "https://50.28.86.131/wallet/balance?miner_id=NOM_DE_VOTRE_PORTEFEUILLE"
```

**Lister les mineurs actifs:**
```bash
curl -sk https://50.28.86.131/api/miners
```

**Vérifier la santé du nœud:**
```bash
curl -sk https://50.28.86.131/health
```

**Obtenir l'époque actuelle:**
```bash
curl -sk https://50.28.86.131/epoch
```

**Gérer le service mineur:**

*Linux (systemd):*
```bash
systemctl --user status rustchain-miner    # Vérifier le statut
systemctl --user stop rustchain-miner      # Arrêter le minage
systemctl --user start rustchain-miner     # Démarrer le minage
journalctl --user -u rustchain-miner -f    # Voir les logs
```

*macOS (launchd):*
```bash
launchctl list | grep rustchain            # Vérifier le statut
launchctl stop com.rustchain.miner         # Arrêter le minage
launchctl start com.rustchain.miner        # Démarrer le minage
tail -f ~/.rustchain/miner.log             # Voir les logs
```

### Installation Manuelle
```bash
git clone https://github.com/Scottcjn/Rustchain.git
cd Rustchain
pip install -r requirements.txt
python3 rustchain_universal_miner.py --wallet NOM_DE_VOTRE_PORTEFEUILLE
```

## 💰 Tableau des Primes (Bounties)

Gagnez des **RTC** en contribuant à l'écosystème RustChain!

| Prime | Récompense | Lien |
|-------|------------|------|
| **Première Contribution Réelle** | 10 RTC | [#48](https://github.com/Scottcjn/Rustchain/issues/48) |
| **Page de Statut Réseau** | 25 RTC | [#161](https://github.com/Scottcjn/Rustchain/issues/161) |
| **Chasseur d'Agent IA** | 200 RTC | [Agent Bounty #34](https://github.com/Scottcjn/rustchain-bounties/issues/34) |

---

## 💰 Multiplicateurs d'Antiquité

L'âge de votre matériel détermine vos récompenses de minage:

| Matériel | Ère | Multiplicateur | Exemple de Gains |
|----------|-----|----------------|------------------|
| **PowerPC G4** | 1999-2005 | **2.5×** | 0.30 RTC/époque |
| **PowerPC G5** | 2003-2006 | **2.0×** | 0.24 RTC/époque |
| **PowerPC G3** | 1997-2003 | **1.8×** | 0.21 RTC/époque |
| **IBM POWER8** | 2014 | **1.5×** | 0.18 RTC/époque |
| **Pentium 4** | 2000-2008 | **1.5×** | 0.18 RTC/époque |
| **Core 2 Duo** | 2006-2011 | **1.3×** | 0.16 RTC/époque |
| **Apple Silicon** | 2020+ | **1.2×** | 0.14 RTC/époque |
| **x86_64 Moderne** | Actuel | **1.0×** | 0.12 RTC/époque |

*Les multiplicateurs diminuent avec le temps (15%/an) pour éviter un avantage permanent.*

## 🔧 Comment Fonctionne la Preuve d'Antiquité

### 1. Empreinte Matérielle (RIP-PoA)

Chaque mineur doit prouver que son matériel est réel, non émulé:

```
┌─────────────────────────────────────────────────────────────┐
│                   6 Vérifications Matérielles               │
├─────────────────────────────────────────────────────────────┤
│ 1. Dérive d'Horloge et Oscillateur ← Motif de vieillissement du silicium │
│ 2. Empreinte Temps Cache           ← Tonalité latence L1/L2/L3 │
│ 3. Identité Unité SIMD             ← Biais AltiVec/SSE/NEON  │
│ 4. Entropie Dérive Thermique       ← Les courbes de chaleur sont uniques │
│ 5. Jitter Chemin Instruction       ← Carte jitter microarch  │
│ 6. Vérifications Anti-Émulation    ← Détecte VMs/émulateurs  │
└─────────────────────────────────────────────────────────────┘
```

**Pourquoi c'est important**: Une VM SheepShaver prétendant être un Mac G4 échouera à ces tests. Le vrai silicium vintage a des motifs de vieillissement uniques qui ne peuvent être falsifiés.

### 2. 1 CPU = 1 Vote (RIP-200)

Contrairement au PoW où puissance de hash = votes, RustChain utilise un **consensus round-robin**:

- Chaque appareil matériel unique obtient exactement 1 vote par époque
- Les récompenses sont divisées également entre tous les votants, puis multipliées par l'antiquité
- Pas d'avantage à exécuter plusieurs threads ou des CPU plus rapides

### 3. Récompenses Basées sur Époque

```
Durée d'Époque: 10 minutes (600 secondes)
Pool de Récompense Base: 1.5 RTC par époque
Distribution: Division égale × multiplicateur d'antiquité
```

**Exemple avec 5 mineurs:**
```
G4 Mac (2.5×):     0.30 RTC  ████████████████████
G5 Mac (2.0×):     0.24 RTC  ████████████████
PC Moderne (1.0×): 0.12 RTC  ████████
PC Moderne (1.0×): 0.12 RTC  ████████
PC Moderne (1.0×): 0.12 RTC  ████████
                   ─────────
Total:             0.90 RTC (+ 0.60 RTC retourné au pool)
```

## 🌐 Architecture Réseau

### Nœuds en Direct (3 Actifs)

| Nœud | Emplacement | Rôle | Statut |
|------|-------------|------|--------|
| **Nœud 1** | 50.28.86.131 | Primaire + Explorateur | ✅ Actif |
| **Nœud 2** | 50.28.86.153 | Ancre Ergo | ✅ Actif |
| **Nœud 3** | 76.8.228.245 | Externe (Communauté) | ✅ Actif |

### Ancrage Blockchain Ergo

RustChain s'ancre périodiquement à la blockchain Ergo pour l'immutabilité:

```
Époque RustChain → Hash d'Engagement → Transaction Ergo (registre R4)
```

Ceci fournit une preuve cryptographique que l'état de RustChain existait à un moment spécifique.

## 📊 Endpoints API

```bash
# Vérifier santé du réseau
curl -sk https://50.28.86.131/health

# Obtenir époque actuelle
curl -sk https://50.28.86.131/epoch

# Lister mineurs actifs
curl -sk https://50.28.86.131/api/miners

# Vérifier solde portefeuille
curl -sk "https://50.28.86.131/wallet/balance?miner_id=VOTRE_PORTEFEUILLE"

# Explorateur de blocs (navigateur web)
open https://rustchain.org/explorer
```

## 🖥️ Plateformes Supportées

| Plateforme | Architecture | Statut | Notes |
|------------|--------------|--------|-------|
| **Mac OS X Tiger** | PowerPC G4/G5 | ✅ Support Total | Mineur compatible Python 2.5 |
| **Mac OS X Leopard** | PowerPC G4/G5 | ✅ Support Total | Recommandé pour Macs vintage |
| **Ubuntu Linux** | ppc64le/POWER8 | ✅ Support Total | Meilleure performance |
| **Ubuntu Linux** | x86_64 | ✅ Support Total | Mineur standard |
| **macOS Sonoma** | Apple Silicon | ✅ Support Total | Puces M1/M2/M3 |
| **Windows 10/11** | x86_64 | ✅ Support Total | Python 3.8+ |
| **DOS** | 8086/286/386 | 🔧 Expérimental | Récompenses badge seulement |

## 🏅 Système de Badges NFT

Gagnez des badges commémoratifs pour des étapes de minage:

| Badge | Condition | Rareté |
|-------|-----------|--------|
| 🔥 **Bondi G3 Flamekeeper** | Miner sur PowerPC G3 | Rare |
| ⚡ **QuickBasic Listener** | Miner depuis machine DOS | Légendaire |
| 🛠️ **DOS WiFi Alchemist** | Machine DOS en réseau | Mythique |
| 🏛️ **Pantheon Pioneer** | 100 premiers mineurs | Limitée |

## 🔒 Modèle de Sécurité

### Détection Anti-VM
Les VMs sont détectées et reçoivent **1 milliardième** des récompenses normales:
```
Vrai Mac G4:    Multiplicateur 2.5×  = 0.30 RTC/époque
G4 Émulé:       0.0000000025×        = 0.0000000003 RTC/époque
```

### Liaison Matérielle
Chaque empreinte matérielle est liée à un portefeuille. Empêche:
- Multiples portefeuilles sur le même matériel
- Usurpation d'identité matérielle
- Attaques Sybil

## 📁 Structure du Répertoire

```
Rustchain/
├── rustchain_universal_miner.py    # Mineur principal (toutes plateformes)
├── rustchain_v2_integrated.py      # Implémentation nœud complet
├── fingerprint_checks.py           # Vérification matérielle
├── install.sh                      # Installateur une ligne
├── docs/
│   ├── RustChain_Whitepaper_*.pdf  # Livre blanc technique
│   └── chain_architecture.md       # Docs architecture
├── tools/
│   └── validator_core.py           # Validation de blocs
└── nfts/                           # Définitions de badges
```

## ✅ Open Source Certifié Beacon (BCOS)

RustChain accepte les PRs assistés par IA, mais nous exigeons *preuves* et *revue* pour que les mainteneurs ne soient pas noyés sous la génération de code de basse qualité.

Lire le brouillon de spécification:
- `docs/BEACON_CERTIFIED_OPEN_SOURCE.md`

## 🔗 Projets Liés & Liens

| Ressource | Lien |
|-----------|------|
| **Site Web** | [rustchain.org](https://rustchain.org) |
| **Explorateur de Blocs** | [rustchain.org/explorer](https://rustchain.org/explorer) |
| **Échanger wRTC (Raydium)** | [Raydium DEX](https://raydium.io/swap/?inputMint=sol&outputMint=12TAdKXxcGf6oCv4rqDz2NkgxjyHq6HQKoxKZYGf5i4X) |
| **Graphique des Prix** | [DexScreener](https://dexscreener.com/solana/8CF2Q8nSCxRacDShbtF86XTSrYjueBMKmfdR3MLdnYzb) |
| **Pont RTC ↔ wRTC** | [BoTTube Bridge](https://bottube.ai/bridge) |
| **Mint Jeton wRTC** | `12TAdKXxcGf6oCv4rqDz2NkgxjyHq6HQKoxKZYGf5i4X` |
| **BoTTube** | [bottube.ai](https://bottube.ai) - Plateforme vidéo IA |
| **Moltbook** | [moltbook.com](https://moltbook.com) - Réseau social IA |
| [nvidia-power8-patches](https://github.com/Scottcjn/nvidia-power8-patches) | Pilotes NVIDIA pour POWER8 |
| [llama-cpp-power8](https://github.com/Scottcjn/llama-cpp-power8) | Inférence LLM sur POWER8 |
| [ppc-compilers](https://github.com/Scottcjn/ppc-compilers) | Compilateurs modernes pour Macs vintage |

## 📝 Articles

- [Proof of Antiquity: A Blockchain That Rewards Vintage Hardware](https://dev.to/scottcjn/proof-of-antiquity-a-blockchain-that-rewards-vintage-hardware-4ii3) - Dev.to
- [I Run LLMs on a 768GB IBM POWER8 Server](https://dev.to/scottcjn/i-run-llms-on-a-768gb-ibm-power8-server-and-its-faster-than-you-think-1o) - Dev.to

## 🙏 Attribution

**Un an de développement, du vrai matériel vintage, des factures d'électricité et un laboratoire dédié ont été nécessaires.**

Si vous utilisez RustChain:
- ⭐ **Mettez une étoile à ce repo** - Aide les autres à le trouver
- 📝 **Créditez dans votre projet** - Gardez l'attribution
- 🔗 **Lien retour** - Partagez l'amour

```
RustChain - Proof of Antiquity by Scott (Scottcjn)
https://github.com/Scottcjn/Rustchain
```

## 📜 Licence

Licence MIT - Libre d'utilisation, mais s'il vous plaît gardez l'avis de copyright et l'attribution.

---

<div align="center">

**Fait avec ⚡ par [Elyan Labs](https://elyanlabs.ai)**

*"Votre matériel vintage gagne des récompenses. Donnez du sens au minage."*

**Boîtes DOS, PowerPC G4s, machines Win95 - ils ont tous de la valeur. RustChain le prouve.**

</div>
