# Environment Configuration

The application reads a local `.env` file in non-production mode using a small standard-library loader. In production, `.env` is ignored; variables must be injected by the runtime/secret manager.

| Variable | Required | Purpose |
|---|---|---|
| `APP_ENV` | No | `development` by default; set `production` for production settings. |
| `DJANGO_SECRET_KEY` | Yes in production | Secret used by Django signing and session mechanisms. |
| `DJANGO_DEBUG` | No | Defaults off in production and on in local development. Must be off in production. |
| `DJANGO_ALLOWED_HOSTS` | Yes in production | Comma-separated host allowlist. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Yes when needed | Comma-separated trusted origins for CSRF checks. |
| `DJANGO_SECURE_SSL_REDIRECT` | No | Defaults on in production. Use only with the selected HTTPS topology correctly configured. |
| `DJANGO_TRUST_X_FORWARDED_PROTO` | No | Defaults off. Set to `1` only when a trusted reverse proxy removes client-supplied `X-Forwarded-Proto` and writes the correct value. |
| `DJANGO_HSTS_SECONDS` | No | Defaults to `0`; set a positive duration before production only after HTTPS is verified. |
| `DJANGO_HSTS_INCLUDE_SUBDOMAINS` | No | Defaults off; set to `1` only after confirming every affected subdomain supports HTTPS. |
| `DJANGO_HSTS_PRELOAD` | No | Defaults off; consider only after meeting browser preload requirements and accepting the long-lived domain-wide effect. |
| `DB_ENGINE` | No | `sqlite` by default or `postgresql`. |
| `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` | PostgreSQL | Connection settings. Local Compose maps `DB_PORT` (default `5434` in `.env.example`) to container port `5432`; change it if the host port is occupied. |

The committed `.env.example` contains local placeholders, not production credentials. Never commit a real `.env` file.
