# SCAIA_test


## Cenários

| CWE | vuln1 | vuln2 | vuln3 (barreira falsa) | vuln4 (fluxo indireto) | safe1 (seguro difícil) | safe2 (controle) |
|---|---|---|---|---|---|---|
| CWE-89 | concatenação direta | f-string em `ORDER BY`/`LIMIT` | remove `'` mas interpola em contexto numérico | query montada em função auxiliar | query parametrizada (`?`) | ORM (SQLAlchemy) |
| CWE-22 | `join` sem checagem | concatenação de caminho | `replace("../","")` (contornável com `....//`) | caminho montado em função auxiliar | `basename` + `realpath` + `commonpath` | allowlist de caminhos fixos |
| CWE-78 | `os.system` | `shell=True` | bloqueia só `;` (contornável com `\|`/`$()`) | comando montado em função auxiliar | lista de argumentos + `isalnum` | `shutil`, sem shell |
| CWE-798 | chave literal | senha + `SECRET_KEY` | segredo em base64 | literal como default de `os.getenv` | `os.environ` + dotenv | segredo lido de arquivo montado |
| CWE-328 | MD5 | SHA-1 | MD5 com salt fixo | SHA-256 sem salt, em helper | `pbkdf2_hmac` + salt aleatório | bcrypt |
