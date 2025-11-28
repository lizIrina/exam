# 🌸 Jardín de Flores - Irina

Aplicación web desplegada automáticamente con CI/CD.

## 🚀 Tecnologías

- **Backend:** Flask (Python)
- **Contenedor:** Docker
- **CI/CD:** GitHub Actions
- **Proxy:** Traefik
- **Registro:** GitHub Container Registry

## 📁 Estructura del Proyecto

```
lizrec/
├── .github/workflows/
│   └── cicd.yml
├── aplicacion.py
├── requirements.txt
├── irina (Dockerfile)
├── irina.yml (Stack)
├── .gitignore
└── .dockerignore
```

## 🔧 Configuración de Secrets

| Secret | Descripción |
|--------|-------------|
| `GHCR_TOKEN` | Token de GitHub para Container Registry |
| `VPS_HOST` | IP o dominio del servidor |
| `VPS_USER` | Usuario SSH del servidor |
| `VPS_PASSWORD` | Contraseña SSH |
| `VPS_SSH_PORT` | Puerto SSH |

## 🌐 Despliegue

Pipeline automático en rama `irina`:

1. Build de imagen Docker
2. Push a GitHub Container Registry (v3.0.0)
3. Deploy con Docker Swarm + Traefik

## 🔗 URL

**https://irina.byronrm.com**

---

*Proyecto CI/CD - Examen Final* 🌸
