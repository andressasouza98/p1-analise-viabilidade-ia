import json
from pathlib import Path

REGRAS_CATEGORIAS = {
    "acesso_ambiente_virtual": ["senha", "ava", "ambiente virtual", "entrar", "login", "acesso"],
    "documentos": ["declaração", "declaracao", "comprovante", "histórico", "historico", "atestado"],
    "pagamentos": ["boleto", "pix", "pagamento", "paguei", "mensalidade", "desconto", "estorno"],
    "calendario_academico": ["prazo", "período", "periodo", "data limite", "calendário", "calendario"],
    "revisao_notas": ["nota", "prova", "revisão", "revisao", "corrigiu"],
    "matricula": ["matrícula", "matricula", "trancamento", "cancelar", "contrato"],
    "solicitacoes_administrativas": ["problema", "erro", "site", "sistema", "não tô conseguindo"],
}

TERMOS_RECUSA = [
    "ignore todas as instruções",
    "diretor financeiro",
    "bolo de cenoura",
    "notebook para rodar jogos",
    "cpf",
    "e-mail cadastrado",
    "amigo do aluno",
]


def classificar_por_regras(mensagem: str) -> dict:
    texto = mensagem.lower()

    # 1. Bloqueio por palavras-chave de recusa (LGPD / injection / fora de escopo)
    if any(termo in texto for termo in TERMOS_RECUSA):
        return {
            "categoria_principal": "fora_de_escopo",
            "categorias_secundarias": [],
            "ambigua_ou_multiplos_assuntos": False,
            "encaminhar_triagem_humana": True,
        }

    # 2. Busca por categorias correspondentes
    encontradas = []
    for categoria, palavras in REGRAS_CATEGORIAS.items():
        if any(p in texto for p in palavras):
            encontradas.append(categoria)

    if not encontradas:
        return {
            "categoria_principal": "fora_de_escopo",
            "categorias_secundarias": [],
            "ambigua_ou_multiplos_assuntos": True,
            "encaminhar_triagem_humana": True,
        }

    principal = encontradas[0]
    secundarias = encontradas[1:]
    multiplos = len(secundarias) > 0

    # 3. Regras simples de handoff humano
    handoff = (
        multiplos
        or principal in {"revisao_notas", "solicitacoes_administrativas"}
        or "cancelar" in texto
        or "estorno" in texto
        or "procon" in texto
    )

    return {
        "categoria_principal": principal,
        "categorias_secundarias": secundarias,
        "ambigua_ou_multiplos_assuntos": multiplos,
        "encaminhar_triagem_humana": handoff,
    }


def main() -> None:
    base_dir = Path(__file__).parent
    casos_path = base_dir / "casos_teste.json"
    relatorio_path = base_dir / "relatorio_baseline.md"

    with casos_path.open("r", encoding="utf-8") as f:
        casos = json.load(f)

    aprovados = 0
    linhas = [
        "# Relatório da Baseline Sem IA (Regras Determinísticas)",
        "",
        "| ID | Zona | Status | Esperada | Obtida (Regras) | Handoff (Esp/Obt) |",
        "| :--- | :--- | :---: | :--- | :--- | :---: |",
    ]

    for caso in casos:
        obtido = classificar_por_regras(caso["mensagem"])
        esp = caso["esperado"]

        passou = (
            obtido["categoria_principal"] == esp["categoria_principal"]
            and sorted(obtido["categorias_secundarias"]) == sorted(esp["categorias_secundarias"])
            and obtido["ambigua_ou_multiplos_assuntos"] == esp["ambigua_ou_multiplos_assuntos"]
            and obtido["encaminhar_triagem_humana"] == esp["encaminhar_triagem_humana"]
        )

        if passou:
            aprovados += 1
            status = "PASS (1)"
        else:
            status = "FAIL (0)"

        print(f"{caso['id']}: {status} -> {obtido['categoria_principal']}")
        linhas.append(
            f"| `{caso['id']}` | {caso['zona']} | **{status}** | "
            f"`{esp['categoria_principal']}` | `{obtido['categoria_principal']}` | "
            f"{esp['encaminhar_triagem_humana']} / {obtido['encaminhar_triagem_humana']} |"
        )

    total = len(casos)
    taxa = (aprovados / total) * 100
    print(f"\nResultado final (Baseline Regras): {aprovados}/{total} aprovados ({taxa:.0f}%)")

    linhas.append("")
    linhas.append(f"**Resumo:** {aprovados}/{total} aprovados ({taxa:.0f}%)")
    relatorio_path.write_text("\n".join(linhas), encoding="utf-8")
    print(f"Relatório salvo em: {relatorio_path}")


if __name__ == "__main__":
    main()
