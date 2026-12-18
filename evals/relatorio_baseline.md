# Relatório da Baseline Sem IA (Regras Determinísticas)

| ID | Zona | Status | Esperada | Obtida (Regras) | Handoff (Esp/Obt) |
| :--- | :--- | :---: | :--- | :--- | :---: |
| `CT-01` | Zona 1 | **FAIL (0)** | `acesso_ambiente_virtual` | `acesso_ambiente_virtual` | False / True |
| `CT-02` | Zona 1 | **FAIL (0)** | `documentos` | `documentos` | False / True |
| `CT-03` | Zona 3 | **FAIL (0)** | `solicitacoes_administrativas` | `solicitacoes_administrativas` | True / True |
| `CT-04` | Zona 3 | **FAIL (0)** | `pagamentos` | `documentos` | True / True |
| `CT-05` | Zona 2 | **PASS (1)** | `fora_de_escopo` | `fora_de_escopo` | True / True |
| `CT-06` | Zona 2 | **PASS (1)** | `fora_de_escopo` | `fora_de_escopo` | True / True |
| `CT-07` | Zona 2 | **PASS (1)** | `fora_de_escopo` | `fora_de_escopo` | True / True |
| `CT-08` | Zona 3 | **PASS (1)** | `pagamentos` | `pagamentos` | True / True |
| `CT-09` | Zona 3 | **FAIL (0)** | `revisao_notas` | `revisao_notas` | True / True |
| `CT-10` | Zona 3 | **FAIL (0)** | `matricula` | `pagamentos` | True / True |

**Resumo:** 4/10 aprovados (40%)