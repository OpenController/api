# OpenController API

> Central API server for the OpenController project - A community-driven controller mapping repository with reputation system.

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-00a393.svg)](https://fastapi.tiangolo.com)

## 🎮 What is OpenController?

OpenController is an open-source project that allows you to use any controller with games and emulators by:

1. **Reverse engineering** controller inputs (buttons, sticks, gyro)
2. **Mapping** them to virtual Xbox controllers and cemuhook protocol
3. **Sharing** mappings through a **community-driven API** with reputation system

This repository contains the **API server** that powers the mapping database.

---

## 📦 Features

- 🗄️ **Controller Mapping Database** - Store and retrieve controller mappings by VID/PID
- ⭐ **Reputation System** - Community voting and trusted contributor badges
- 🔐 **GitHub OAuth** - Secure authentication for contributors
- 🚀 **Fast API** - Built with FastAPI for high performance
- 📊 **Auto-generated Docs** - Interactive API documentation at /docs
- 🔒 **Rate Limiting** - Redis-based rate limiting to prevent abuse
- 🌐 **CORS Support** - Cross-origin resource sharing for web clients
- 📈 **Prometheus Metrics** - Built-in monitoring endpoint
- ✅ **Mapping Validation** - Automatic validation of uploaded mappings

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Redis (optional but recommended)
- Git

### Installation (Windows)

Run the automated setup script as Administrator:

``` powershell
cd deployment
.\setup-windows.ps1
```

### Manual Installation (Linux/Mac)

``` bash
# Clone the repository
git clone https://github.com/opencontroller/opencontroller-api.git
cd opencontroller-api

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env
nano .env

# Setup database
createdb opencontroller
alembic upgrade head

# Start the server
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

---

## ⚙️ Configuration

### 1. Domain Setup

Edit .env and set your domain:

``` env
DOMAIN=your-domain.com
```

### 2. Generate Secret Key

**Option A**: Go to https://randomkeygen.com/ and select "CodeIgniter Encryption Keys"

**Option B**: Generate via command line

``` bash
# Linux/Mac
openssl rand -hex 32

# Windows PowerShell
$bytes = New-Object byte[] 32; [Security.Cryptography.RNGCryptoServiceProvider]::Create().GetBytes($bytes); [BitConverter]::ToString($bytes).Replace("-","").ToLower()
```

### 3. GitHub OAuth Setup

1. Go to https://github.com/settings/developers
2. Create a new OAuth App
3. Set Homepage URL to your domain
4. Set Callback URL to: your-domain.com/auth/github/callback
5. Copy Client ID and Secret to .env

### 4. Database Setup

``` bash
createdb opencontroller
alembic upgrade head
```

---

## 🐳 Docker Deployment

``` bash
cd deployment
docker-compose up -d
```

---

## ☁️ Cloudflare Tunnel Setup

For secure self-hosting without exposing ports:

``` bash
# Install cloudflared
winget install Cloudflare.cloudflared

# Create tunnel
cloudflared tunnel login
cloudflared tunnel create opencontroller
```

Add to your tunnel config:

``` yaml
ingress:
  - hostname: your-domain.com
    service: http://localhost:8000
  - service: http_status:404
```

---

## 📚 API Documentation

Once running:

- Interactive Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health
- Metrics: http://localhost:8000/metrics

---

## 🧪 Development

### Run Tests

``` bash
pytest
```

### Database Migrations

``` bash
# Create migration
alembic revision --autogenerate -m "description"

# Apply
alembic upgrade head
```

---

## 📊 Project Structure

```
opencontroller-api/
├── src/
│   ├── main.py
│   ├── config.py
│   ├── models.py
│   ├── api/
│   └── services/
├── alembic/
├── deployment/
├── tests/
└── requirements.txt
```

---

## 🤝 Contributing

See CONTRIBUTING.md for guidelines.

Quick start:
1. Fork the repository
2. Create a feature branch
3. Make changes and add tests
4. Submit a Pull Request

---

## 📜 License

AGPL-3.0 - See LICENSE file

**What this means:**
- ✅ Use, modify, and distribute freely
- ⚠️ If you run this as a web service, you MUST share your source code
- ⚠️ All derivatives must also be AGPL-3.0

---

## 🔗 Related Repositories

- [opencontroller](https://github.com/opencontroller/opencontroller) - User-facing Qt application
- [opencontroller-re](https://github.com/opencontroller/opencontroller-re) - Reverse engineering tool
- [opencontroller-core](https://github.com/opencontroller/opencontroller-core) - Shared library

---

## 💬 Support

- Issues: https://github.com/opencontroller/opencontroller-api/issues
- Discussions: https://github.com/opencontroller/opencontroller-api/discussions

---

## 🙏 Acknowledgments

- FastAPI - Modern Python web framework
- ViGEmBus - Virtual gamepad emulation
- cemuhook - Motion control protocol

---

**Made with ❤️ by the OpenController community**