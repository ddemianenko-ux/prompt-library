PROMPTS = {

    "dockerfile_generation": lambda language, framework: f"""
You are a senior DevOps engineer.
Generate a multi-stage Dockerfile for:
Language: {language}
Framework: {framework}
Requirements:
- Production ready
- Small image size
- Use best practices
- Add healthcheck
""",

    "github_actions": lambda project: f"""
You are a CI/CD engineer.
Create GitHub Actions workflow for:
Project: {project}
Requirements:
- Install dependencies
- Run tests
- Build application
- Deploy after successful build
""",

    "nginx_ssl": lambda domain: f"""
You are an infrastructure engineer.
Create Nginx reverse proxy config with SSL for:
Domain: {domain}
Requirements:
- HTTPS redirect
- Security headers
- Gzip enabled
""",

    "docker_compose": lambda services: f"""
Create docker-compose.yml for services:
{services}
Requirements:
- Use bridge network
- Environment variables
- Volumes for persistence
""",

    "prometheus_alerts": lambda api_name: f"""
Generate Prometheus alert rules for API:
{api_name}
Include:
- High CPU usage
- High memory usage
- Error rate alerts
- Downtime detection
""",

    "linux_hardening": lambda distro: f"""
You are a Linux security expert.
Create security hardening checklist for:
Distribution: {distro}
Include firewall, SSH, updates, permissions.
""",

    "backup_script": lambda db: f"""
Create automated backup script for:
Database: {db}
Requirements:
- Cron compatible
- Compress backups
- Delete old backups after 7 days
""",

    "healthcheck_design": lambda service: f"""
Design health check endpoint for:
Service: {service}
Include:
- Database connectivity check
- Memory usage
- Uptime information
""",

    "log_standardization": lambda stack: f"""
Create standardized log format for:
Stack: {stack}
Requirements:
- JSON logs
- Timestamp
- Request ID
- Error level
""",

    "tls_review": lambda config: f"""
Review SSL/TLS configuration:
{config}
Analyze:
- Weak ciphers
- TLS version
- Security improvements
"""
}