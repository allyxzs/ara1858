<p align="center"><img src="assets/demo.gif" alt="ARA 1858 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1858 logo" width="120"></p>

# ARA 1858 — Planejador de Peregrinação a Pé

**Etapas, hospedagem, pontos de água e dias de descanso para a longa caminhada — concha a concha.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1858/actions/workflows/ci.yml/badge.svg)

## O que faz

Liste cada etapa com distância, se há hospedagem no fim e quantos pontos de água espera; o planejador soma distância e horas de caminhada, conta dias e descansos no seu ritmo e sinaliza etapas longas demais, lacunas de hospedagem e trechos secos.

- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística, gráfico SVG do próprio código
- Sem dependências externas. Só biblioteca padrão. (Python)

## Interface

![ARA 1858](assets/print.png)

## Demo determinística (offline, dados fictícios fixos) — resultados principais

| | |
|---|---|
| Distância total (km) | 174.0 |
| Horas de caminhada | 41.4 |
| Dias de caminhada | 7 |
| Dias de descanso | 1 |
| Dias no total | 8 |
| Etapa mais longa (km) | 31.0 |
| Etapas sem hospedagem | 1 |
| Pontos de água | 15 |
| Conchas marcadoras (a cada 25 km) | 7 |

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

```bash
./bin/ara1858 demo
./bin/ara1858 plan exemplo/plano.json
./bin/ara1858 grafico assets/grafico.svg
./bin/ara1858 serve   # http://127.0.0.1:18580
make check           # verificação completa: testes + diff do gráfico + demo + exemplo
```

## API JSON local

- `GET /api/health` → `{"ok":true,"agente":"ara1858","porta":18580}`
- `GET /api/demo` → demo input + result
- `POST /api/plan` with the JSON shape of `exemplo/plano.json`

## Testes

```bash
make test
```

Tests cover the domain calculations, the three interface languages (same
i18n key set in EN/PT/ES, selector, saved preference) and that the three
READMEs exist and link to each other.

## Privacidade

Tudo roda na sua máquina: o servidor escuta só em `127.0.0.1:18580`, sem contas, sem chamadas à nuvem, sem CDN e sem telemetria. Seus dados nunca saem do computador.

## Limites honestos

Distâncias, hospedagem e pontos de água são o que você informa — trilhas, albergues e fontes mudam com a estação e a manutenção. Verifique em fontes locais atuais e não dependa deste planejador para decisões de segurança.

## Licença

MIT — veja [LICENSE](LICENSE).
