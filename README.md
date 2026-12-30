# Lab 01: Triage y hardening básico en Windows

- **Fecha:** 29/12/2026
- **Hallazgo:** Proceso `mysqld.exe` (PID 6244) escuchando en `0.0.0.0:3306` y `33060`.
- **Comandos usados:** `netstat -ano`, `tasklist /FI "PID eq 6244"`, `netsh advfirewall show allprofiles state`.
- **Estado del firewall:** Activo en perfiles Dominio, Privado y Público.
- **Riesgo:** Superficie de ataque innecesaria si no se usa o si queda expuesta.
- **Recomendación:** Confirmar origen, restringir a `127.0.0.1` si es solo local o detener el servicio.
