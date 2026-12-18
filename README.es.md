<p align="center"><img src="assets/demo.gif" alt="ARA 2006 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2006 logo" width="120"></p>

# ARA 2006 — Laboratorio de Sensores de Coche Autónomo

**Fusión de lidar, cámara y radar explicada con números: dónde ve el coche y dónde está ciego.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2006/actions/workflows/ci.yml/badge.svg)

## Qué hace

Desde alcances de lidar, cámara y radar, campo de visión, lluvia, oscuridad y objetos estima alcance fusionado, cobertura, puntos ciegos, confianza, redundancia y distancia fiable de detección.

- Interfaz única: superposición de conos de sensores (dark premium dashboard, accent `#fb923c`)
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interfaz

![ARA 2006](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3)

```bash
./bin/ara2006 demo
./bin/ara2006 fuse exemplo/entrada.json
./bin/ara2006 grafico assets/grafico.svg
./bin/ara2006 serve   # http://127.0.0.1:20060
make check
```

## Demo determinista

```text
ARA 2006 — Self-Driving Sensor Lab (demo, 2026-12-18)
verdict: degraded
- fused_range_m: 106.41 m
- coverage_pct: 51.33 %
- blind_spot_pct: 48.67 %
- confidence_pct: 51.81 %
- redundancy: 0.39
- detection_m: 55.13 m
warnings: blind, camera_short
```

## Entrada de ejemplo

See [`exemplo/entrada.json`](exemplo/entrada.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara2006","porta":20060}` |
| GET | `/api/demo` | resultado de la demo determinista |
| POST | `/api/fuse` | ejecuta el análisis con tu JSON |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Se ejecuta solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con preferencia guardada en `localStorage`.

## Límites honestos

Un modelo educativo con física simplificada. No es un caso de seguridad de ningún vehículo y no sustituye documentación del fabricante, regulación ni ingeniería profesional.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
