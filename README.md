# OpenClaw Experimente

Dieses Repository enthält Anleitungen und Code für verschiedene Experimente mit [OpenClaw](https://github.com/openclaw/openclaw) in Kombination mit kostenlosen KI-Modellen.

## Modelle und APIs

### NVIDIA NIM API (Kostenlos)

NVIDIA bietet Zugang zu verschiedenen KI-Modellen über ihre NIM API:

- **Kimi K2.5** (Moonshot AI): 1000 Requests/Tag, 200K Kontext
- **DeepSeek V3.2**: 1000 Requests/Tag
- **Gemini 3.0 Flash** (Google): 1000 Requests/Tag

### Moonshot API (Direkt)

- 1.5M Token/Monat kostenlos
- Bietet Zugang zu Kimi-Modellen

## Deployment-Optionen

### GitHub Codespaces

Schnelle und einfache Einrichtung über [free-the-claw](https://github.com/polats/free-the-claw):

1. Repository öffnen: [Direkter Link zu Codespaces](https://codespaces.new/polats/free-the-claw?quickstart=1)
2. NVIDIA API Key als Secret hinzufügen
3. Nach dem Build auf Port 18789 mit Token 'changeme' zugreifen

Kostenlos mit GitHub Codespaces Free Tier (120 Core-Stunden/Monat, etwa 60 Stunden mit 2 Cores).

### Railway

Einfachere Alternative zu Oracle Cloud:

- Ein-Klick-Deployment 
- Begrenzte kostenlose Nutzung im Free Tier

### Oracle Cloud Free Tier

- Immer kostenlos (Always Free)-Instanzen für längerfristigen Betrieb
- Komplexere Einrichtung, aber dauerhaft kostenlos

## Systemprompts

Anpassungen für verschiedene Personas:

- **OpenClaw Deutschland 🐙🧠**: Playfully technical mit Deutsch-Englisch Code-Switching

## Erste Schritte

1. NVIDIA API Key beantragen: [build.nvidia.com](https://build.nvidia.com)
2. Eine der Deployment-Optionen auswählen
3. OpenClaw installieren und konfigurieren
4. Modell wählen mit `openclaw use [modelname]`

## Resourcen

- [OpenClaw GitHub](https://github.com/openclaw/openclaw)
- [Kimi K2.5 mit OpenClaw Tutorial](https://tapan-d.medium.com/openclaw-and-kimi-k2-5-from-claude-to-free-in-5-minutes-52a5f56e45e4)
- [Free-the-Claw Repository](https://github.com/polats/free-the-claw)