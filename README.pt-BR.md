<p align="center"><img src="assets/demo.gif" alt="ARA 2006 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2006 logo" width="120"></p>

# ARA 2006 — Laboratório de Sensores de Carro Autônomo

**Fusão de lidar, câmera e radar explicada com números — onde o carro enxerga e onde é cego.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2006/actions/workflows/ci.yml/badge.svg)

## O que faz

A partir de alcances de lidar, câmera e radar, campo de visão, chuva, escuridão e objetos, estima alcance fundido, cobertura, pontos cegos, confiança, redundância e distância confiável de detecção.

- Interface única: sobreposição de cones de sensores (dark premium dashboard, accent `#fb923c`)
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interface

![ARA 2006](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3)

```bash
./bin/ara2006 demo
./bin/ara2006 fuse exemplo/entrada.json
./bin/ara2006 grafico assets/grafico.svg
./bin/ara2006 serve   # http://127.0.0.1:20060
make check
```

## Demo determinística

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

## Entrada de exemplo

See [`exemplo/entrada.json`](exemplo/entrada.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara2006","porta":20060}` |
| GET | `/api/demo` | resultado da demo determinística |
| POST | `/api/fuse` | executa a análise com seu JSON |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com preferência salva em `localStorage`.

## Limites honestos

Um modelo educacional com física simplificada. Não é um caso de segurança de veículo algum e não substitui documentação do fabricante, regulação ou engenharia profissional.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
