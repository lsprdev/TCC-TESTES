"""Compara duas suítes contra três defeitos fixos em cópias temporárias.

Não chama LLMs, não recupera contexto e não implementa o harness do TCC.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET


ORIGEM = Path(__file__).resolve().parent
ARQUIVOS = (
    "cliente.py", "tarifas.py", "frete.py", "teste_fraco.py", "teste_forte.py",
    "pytest.ini",
)
MUTANTES = (
    {
        "id": "limite_exclusivo",
        "descricao": "Retira indevidamente o desconto VIP em exatamente 5 kg.",
        "arquivo": "frete.py",
        "antes": "peso <= 5",
        "depois": "peso < 5",
    },
    {
        "id": "desconto_incorreto",
        "descricao": "Aplica 10% de desconto no lugar dos 20% especificados.",
        "arquivo": "frete.py",
        "antes": "total *= 0.8",
        "depois": "total *= 0.9",
    },
    {
        "id": "tarifa_incorreta",
        "descricao": "Altera a tarifa fictícia da zona SUL de 10 para 12.",
        "arquivo": "tarifas.py",
        "antes": '"SUL": 10.0',
        "depois": '"SUL": 12.0',
    },
)


def rodar_suite(pasta: Path, suite: str) -> dict:
    xml = pasta / f"resultado_{suite}.xml"
    processo = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", f"teste_{suite}.py",
         f"--junitxml={xml}", "-p", "no:cacheprovider"],
        cwd=pasta,
        text=True,
        capture_output=True,
        timeout=60,
        check=False,
    )
    contagens = {"tests": 0, "failures": 0, "errors": 0, "skipped": 0}
    if xml.exists():
        raiz = ET.parse(xml).getroot()
        suites = [raiz] if raiz.tag == "testsuite" else raiz.findall("testsuite")
        for item in suites:
            for campo in contagens:
                contagens[campo] += int(item.get(campo, 0))
    if processo.returncode == 0 and contagens["tests"] > 0:
        estado = "passou"
    elif (processo.returncode == 1 and contagens["failures"] > 0
          and contagens["errors"] == 0):
        estado = "falhou_por_assercao"
    else:
        estado = "erro_de_execucao"
    return {
        "estado": estado,
        "codigo_saida": processo.returncode,
        "testes": contagens["tests"],
        "falhas": contagens["failures"],
        "erros": contagens["errors"],
        "ignorados": contagens["skipped"],
        "stdout": processo.stdout,
        "stderr": processo.stderr,
    }


def executar() -> dict:
    resultados = []
    # Cada variante e suíte recebem uma pasta nova: nenhum cache ou alteração
    # atravessa execuções; os arquivos originais nunca são editados.
    with tempfile.TemporaryDirectory(prefix="tcc_frete_") as temporario:
        for mutante in (None, *MUTANTES):
            identificador = "original" if mutante is None else mutante["id"]
            variante = {"id": identificador, "suites": {}}
            if mutante is not None:
                variante["mutacao"] = mutante
            for suite in ("fraco", "forte"):
                pasta = Path(temporario) / identificador / suite
                pasta.mkdir(parents=True)
                for nome in ARQUIVOS:
                    shutil.copy2(ORIGEM / nome, pasta / nome)
                if mutante is not None:
                    destino = pasta / mutante["arquivo"]
                    texto = destino.read_text(encoding="utf-8")
                    if texto.count(mutante["antes"]) != 1:
                        raise RuntimeError(
                            f"A mutação {identificador} exige exatamente uma ocorrência."
                        )
                    destino.write_text(
                        texto.replace(mutante["antes"], mutante["depois"], 1),
                        encoding="utf-8",
                    )
                variante["suites"][suite] = rodar_suite(pasta, suite)
            resultados.append(variante)

    resumo = {}
    for suite in ("fraco", "forte"):
        original_valido = resultados[0]["suites"][suite]["estado"] == "passou"
        detectados = sum(
            item["suites"][suite]["estado"] == "falhou_por_assercao"
            for item in resultados[1:]
        )
        erros = sum(
            item["suites"][suite]["estado"] == "erro_de_execucao"
            for item in resultados[1:]
        )
        resumo[suite] = {
            "original_valido": original_valido,
            "mutantes_fixos": len(MUTANTES),
            "mutantes_detectados": detectados if original_valido else None,
            "erros_de_execucao": erros,
        }
    return {
        "tipo": "demonstracao_didatica_deterministica",
        "aviso": (
            "Código e mutantes autorais, escolhidos manualmente. Não são dados "
            "do experimento com agentes e não demonstram superioridade de "
            "modelo, nível de contexto ou ferramenta."
        ),
        "python": sys.version.split()[0],
        "pytest": importlib.metadata.version("pytest"),
        "resumo": resumo,
        "execucoes": resultados,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saida", type=Path, help="Caminho opcional do relatório JSON.")
    args = parser.parse_args()
    try:
        importlib.metadata.version("pytest")
    except importlib.metadata.PackageNotFoundError:
        parser.exit(2, "Instale as dependências: python -m pip install -r requirements.txt\n")
    relatorio = executar()
    texto = json.dumps(relatorio, ensure_ascii=False, indent=2)
    if args.saida is not None:
        args.saida.parent.mkdir(parents=True, exist_ok=True)
        args.saida.write_text(texto + "\n", encoding="utf-8")
    print(texto)
    # Falhas causadas pelos mutantes são esperadas; erros de infraestrutura não.
    return 0 if all(
        item["original_valido"] and item["erros_de_execucao"] == 0
        for item in relatorio["resumo"].values()
    ) else 1


if __name__ == "__main__":
    raise SystemExit(main())
