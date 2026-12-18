<p align="center"><img src="assets/demo.gif" alt="ARA 1858 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1858 logo" width="120"></p>

# ARA 1858 — Planificador de Peregrinación a Pie

**Etapas, alojamiento, puntos de agua y días de descanso para la larga caminata — concha a concha.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1858/actions/workflows/ci.yml/badge.svg)

## Qué hace

Lista cada etapa con distancia, si hay alojamiento al final y cuántos puntos de agua esperas; el planificador suma distancia y horas de caminata, cuenta días y descansos a tu ritmo y marca etapas demasiado largas, huecos de alojamiento y tramos secos.

- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo sin conexión determinista, gráfico SVG del propio código
- Sin dependencias externas. Solo biblioteca estándar. (Python)

## Interfaz

![ARA 1858](assets/print.png)

## Demo determinista (sin conexión, datos ficticios fijos) — resultados clave

| | |
|---|---|
| Distancia total (km) | 174.0 |
| Horas de caminata | 41.4 |
| Días de caminata | 7 |
| Días de descanso | 1 |
| Días en total | 8 |
| Etapa más larga (km) | 31.0 |
| Etapas sin alojamiento | 1 |
| Puntos de agua | 15 |
| Conchas marcadoras (cada 25 km) | 7 |

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

```bash
./bin/ara1858 demo
./bin/ara1858 plan exemplo/plano.json
./bin/ara1858 grafico assets/grafico.svg
./bin/ara1858 serve   # http://127.0.0.1:18580
make check           # verificación completa: pruebas + diff del gráfico + demo + ejemplo
```

## API JSON local

- `GET /api/health` → `{"ok":true,"agente":"ara1858","porta":18580}`
- `GET /api/demo` → demo input + result
- `POST /api/plan` with the JSON shape of `exemplo/plano.json`

## Pruebas

```bash
make test
```

Tests cover the domain calculations, the three interface languages (same
i18n key set in EN/PT/ES, selector, saved preference) and that the three
READMEs exist and link to each other.

## Privacidad

Todo corre en tu máquina: el servidor escucha solo en `127.0.0.1:18580`, sin cuentas, sin llamadas a la nube, sin CDN y sin telemetría. Tus datos nunca salen de la computadora.

## Límites honestos

Las distancias, el alojamiento y los puntos de agua son lo que ingresas — senderos, albergues y fuentes cambian con la temporada y el mantenimiento. Verifica con fuentes locales actuales y no dependas de este planificador para decisiones de seguridad.

## Licencia

MIT — ver [LICENSE](LICENSE).
