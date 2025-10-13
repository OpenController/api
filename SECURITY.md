# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | ✅                 |
| < 1.0   | ❌                 |

## Reporting a Vulnerability

**Do NOT use public issues for security vulnerabilities.**

Use GitHub Security Advisories or contact maintainers privately.

Include:
- Description
- Steps to reproduce
- Potential impact
- Suggested fix (optional)

Response time: Within 48 hours

## Security Best Practices

### For Self-Hosters

1. Never commit .env files
2. Use strong 256-bit SECRET_KEY
3. Keep dependencies updated
4. Use HTTPS (Cloudflare Tunnel provides this)
5. Regular database backups
6. Monitor logs
7. Enable rate limiting (default: enabled)

### For Contributors

1. Never commit secrets
2. Use .env.example for examples
3. Run security checks:

``` bash
pip install safety
safety check
```

## Security Features

- Rate Limiting: 100 requests/min
- Authentication: GitHub OAuth only
- SQL Injection: Protected by SQLAlchemy
- XSS: Pydantic validation
- CORS: Configured per domain

## Dependencies

Check for outdated packages:

``` bash
pip list --outdated
```