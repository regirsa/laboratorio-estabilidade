# Laboratório de estabilidade e escalabilidade

Monitore CPU e RAM em um terminal e compare o processamento de uma fila de
ordens simuladas em outro. Tudo roda localmente, sem rede, privilégios de
administrador ou dados de produção. Requer Python 3.10 ou superior.

## Preparar no Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe monitor.py --csv medicoes.csv
```

Em outro PowerShell na mesma pasta, rode:

```powershell
.\.venv\Scripts\python.exe carga_local.py
```

## Preparar no WSL ou Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python monitor.py --csv medicoes.csv
```

Em outro terminal na mesma pasta, rode:

```bash
.venv/bin/python carga_local.py
```

No WSL 2, o monitor mostra os recursos visíveis ao ambiente Linux. Para observar
o Windows, execute o monitor no PowerShell. Use um ambiente virtual próprio
para cada sistema.

## Fazer e interpretar o teste

1. Deixe o monitor coletar algumas amostras em repouso.
2. Rode `carga_local.py`. Ele coloca as mesmas 120 ordens na fila duas vezes,
   primeiro com um worker e depois com oito. Cada ordem simula 50 ms de espera
   por uma consulta.
3. Compare as ordens concluídas por segundo e a latência p95. O p95 é o tempo
   em que pelo menos 95% das ordens do teste foram concluídas, incluindo a
   espera na fila.
4. Observe se a CPU e a RAM mudaram. A espera simulada ocupa pouco processador.
   O resultado mede o laboratório e depende do computador. Um banco real
   pode impor limites de conexões, throughput e latência.
5. Encerre o monitor com Ctrl+C. Dê outro nome ao CSV para repetir o teste.
   O monitor só cria arquivos novos, preservando os registros anteriores.

Por padrão, o monitor alerta a partir de 85% em CPU ou RAM. Esse limite é
configurável e uma amostra alta indica uso de recursos. Para demonstrar
um alerta, rode `monitor.py --amostras 3 --limite-cpu 0` com o Python do
ambiente virtual.

## Próxima etapa no Controle de Produção

Repita o método com uma cópia de teste e dados simulados. Meça latência,
requisições por segundo e erros para a consulta da fila. Se a latência
aumentar, investigue se o gargalo está na aplicação ou no banco. Em
cibersegurança defensiva, a saturação é um sinal de disponibilidade a
investigar junto com os logs e o tráfego.

## Versionar

Dentro da pasta do projeto:

```bash
git init -b main
git add .
git commit -m "Cria laboratório de estabilidade e escalabilidade"
```

Depois de criar um repositório vazio no GitHub, configure a URL em
`git remote add origin URL_DO_REPOSITORIO` e envie com
`git push -u origin main`. O `.gitignore` exclui os CSVs locais e o ambiente virtual.

## Atualizações de dependências

O arquivo `.github/dependabot.yml` configura a verificação semanal de novas
versões dos pacotes Python do `requirements.txt`. Para receber alertas sobre
vulnerabilidades conhecidas e os PRs com correções, habilite **Dependabot alerts**
e **Dependabot security updates** nas configurações de segurança do repositório.
Ao receber um PR, instale a versão proposta em um ambiente virtual e rode
`monitor.py --amostras 3` antes de fazer o merge.
