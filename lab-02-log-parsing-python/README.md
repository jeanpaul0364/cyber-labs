# Lab 02: Análisis de logs y parseo básico con Python

- **Fecha:** 29/12/2026
- **Archivos:** `parse_log.py`, `sample_auth.log`
- **Hallazgo principal:** La IP `203.0.113.45` registró 3 intentos fallidos (`admin`, `root`) seguidos de 1 `SUCCESS_LOGIN` (`admin`), frente a `198.51.100.12` con 1 fallo sin éxito.
- **Prioridad de triage:** Revisar primero el acceso exitoso correlacionado para confirmar si fue legítimo o un compromiso, y auditar actividad posterior.
