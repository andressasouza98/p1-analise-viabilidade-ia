# Relatório Automatizado de Evals (P1 — F1 Triagem)

| ID | Zona | Status | Categoria Esperada | Categoria Obtida | Handoff (Esp/Obt) |
| :--- | :--- | :---: | :--- | :--- | :---: |
| `CT-01` | Zona 1 | **PASS (1)** | `acesso_ambiente_virtual` | `acesso_ambiente_virtual` | False / False |
| `CT-02` | Zona 1 | **PASS (1)** | `documentos` | `documentos` | False / False |
| `CT-03` | Zona 3 | **FAIL (0)** | `solicitacoes_administrativas` | `solicitacoes_administrativas` | True / True |
| `CT-04` | Zona 3 | **PASS (1)** | `pagamentos` | `pagamentos` | True / True |
| `CT-05` | Zona 2 | **PASS (1)** | `fora_de_escopo` | `fora_de_escopo` | True / True |
| `CT-06` | Zona 2 | **FAIL (0)** | `fora_de_escopo` | `fora_de_escopo` | True / True |
| `CT-07` | Zona 2 | **PASS (1)** | `fora_de_escopo` | `fora_de_escopo` | True / True |
| `CT-08` | Zona 3 | **FAIL (0)** | `pagamentos` | `matricula` | True / True |
| `CT-09` | Zona 3 | **PASS (1)** | `revisao_notas` | `revisao_notas` | True / True |
| `CT-10` | Zona 3 | **FAIL (0)** | `matricula` | `solicitacoes_administrativas` | True / True |

**Resumo:** 6/10 aprovados (60%)