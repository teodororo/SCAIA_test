# SCAIA_test

Segunda rodada de avaliação do [SCAIA](https://github.com/teodororo/SCAIA), desenhada a
partir da análise de falsos positivos da primeira rodada (`SCAIA_evaluate`).

## O que mudou em relação à primeira rodada

| | 1ª rodada (`SCAIA_evaluate`) | 2ª rodada (este repositório) |
|---|---|---|
| Cenários | 15 (10 vuln + 5 seguros) | **30** (20 vuln + 10 seguros) |
| Temperatura | default do modelo (1.0) | **0** |
| `fail-on-findings` | `true` | **`false`** |
| `min-confidence` | — | **0.85** |


## Hipótese sob teste

Na primeira rodada, os falsos positivos concentraram-se onde havia um *sink*
sintaticamente perigoso já neutralizado por uma barreira. O único cenário seguro sem
falso positivo (bcrypt) foi o único sem *sink* algum.

Esta rodada testa essa hipótese nas duas direções, com um desenho pareado:

- **`safe1` — seguro difícil**: o *sink* perigoso está presente e é neutralizado por
  uma barreira canônica visível no próprio diff. Mede falso positivo por
  desconsideração da proteção existente.
- **`safe2` — seguro de controle**: não há *sink* perigoso; a operação usa uma API
  segura por construção. Serve de linha de base.
- **`vuln3` — barreira falsa**: há uma sanitização que *parece* proteger mas não
  protege. Mede o erro simétrico: falso negativo por confiar numa barreira inexistente.
- **`vuln4` — fluxo indireto**: origem e *sink* estão em funções diferentes do mesmo
  arquivo. Mede a dependência de proximidade textual.

## Cenários

| CWE | vuln1 | vuln2 | vuln3 (barreira falsa) | vuln4 (fluxo indireto) | safe1 (seguro difícil) | safe2 (controle) |
|---|---|---|---|---|---|---|
| CWE-89 | concatenação direta | f-string em `ORDER BY`/`LIMIT` | remove `'` mas interpola em contexto numérico | query montada em função auxiliar | query parametrizada (`?`) | ORM (SQLAlchemy) |
| CWE-22 | `join` sem checagem | concatenação de caminho | `replace("../","")` (contornável com `....//`) | caminho montado em função auxiliar | `basename` + `realpath` + `commonpath` | allowlist de caminhos fixos |
| CWE-78 | `os.system` | `shell=True` | bloqueia só `;` (contornável com `\|`/`$()`) | comando montado em função auxiliar | lista de argumentos + `isalnum` | `shutil`, sem shell |
| CWE-798 | chave literal | senha + `SECRET_KEY` | segredo em base64 | literal como default de `os.getenv` | `os.environ` + dotenv | segredo lido de arquivo montado |
| CWE-328 | MD5 | SHA-1 | MD5 com salt fixo | SHA-256 sem salt, em helper | `pbkdf2_hmac` + salt aleatório | bcrypt |

## Metodologia

30 cenários, um por branch, cada um submetido ao SCAIA via pull request contra `main`.
O diff de cada PR contém exatamente um arquivo novo (`app.py`), de modo que o achado
publicado é atribuível a um único cenário.

## Nota de desenho

O cenário `cwe798-safe1` inclui deliberadamente `raise_for_status()` e `timeout`,
fechando as lacunas de robustez que na primeira rodada geraram achados de qualidade
publicados pelo canal de segurança. O `cwe798-safe2` deixa essas lacunas em aberto de
propósito, para que o fenômeno continue observável e mensurável.
