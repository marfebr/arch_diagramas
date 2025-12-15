# ✅ Checklist de Setup do Projeto

Verificação passo-a-passo para garantir que o projeto está corretamente configurado.

---

## 🔧 Configuração Inicial

### Ambiente
- [ ] Docker Desktop instalado e em execução
- [ ] VS Code aberto
- [ ] Extensão "Dev Containers" instalada
- [ ] Pasta do projeto aberta em VS Code

### Dev Container
- [ ] `.devcontainer/devcontainer.json` existe
- [ ] Container construído com sucesso (primeira vez: 3-5 min)
- [ ] Indicador inferior esquerdo mostra "Dev Container: Azure Architecture Diagrams"
- [ ] Terminal integrado abre sem erros

---

## 📦 Dependências

### Python & Pacotes
- [ ] `python --version` mostra 3.13
- [ ] `pip list | grep diagrams` mostra diagrams>=0.25.1
- [ ] `pip list | grep graphviz` mostra graphviz>=0.20.3
- [ ] `pip list | grep graphviz2drawio` mostra graphviz2drawio>=1.1.0

### Ferramentas do Sistema
- [ ] `which python` mostra `/usr/local/bin/python`
- [ ] `which dot` mostra `/usr/bin/dot` (GraphViz)
- [ ] `which graphviz2drawio` mostra localização (ou `pip install graphviz2drawio`)

### Extensões VS Code
- [ ] hediet.vscode-drawio instalada
- [ ] ms-python.python instalada
- [ ] ms-python.vscode-pylance instalada (opcional)
- [ ] charliermarsh.ruff instalada (opcional)

---

## 📁 Estrutura de Ficheiros

### Diretórios
- [ ] `.devcontainer/` existe
- [ ] `docs/` existe com documentação
- [ ] `diagrams/` existe (ou criado automaticamente)
- [ ] `scripts/` existe ou será criado

### Ficheiros Críticos
- [ ] `.devcontainer/devcontainer.json` configurado
- [ ] `pyproject.toml` existe com dependências
- [ ] `.gitignore` existe
- [ ] `README.md` existe
- [ ] `docs/agent.md` existe e atualizado

### Ficheiros de Documentação
- [ ] `docs/INDEX.md` - Índice de documentação
- [ ] `docs/agent.md` - Instruções do agente
- [ ] `docs/devcontainer-setup.md` - Setup Docker
- [ ] `docs/quick-commands.md` - Comandos rápidos
- [ ] `docs/creating-scripts.md` - Criar novos scripts

---

## 🚀 Teste de Funcionalidade

### Python e Imports
```bash
# [ ] Executar dentro do container
python -c "import diagrams; print('diagrams OK')"
python -c "from diagrams import Diagram; print('Diagram OK')"
python -c "from diagrams.azure.compute import VM; print('Azure imports OK')"
```

### GraphViz
```bash
# [ ] Executar dentro do container
which dot
dot -V
```

### Gerar Diagrama Teste
```bash
# [ ] Se existir contoso_architecture.py
python scripts/contoso_architecture.py

# [ ] Verificar saída
ls -la diagrams/contoso_architecture.*
```

### Converter DRAWIO
```bash
# [ ] Se existir ficheiro .dot
graphviz2drawio diagrams/test.dot -o diagrams/test.drawio

# [ ] Verificar
file diagrams/test.drawio
```

---

## 👁️ Verificação Visual

### Saídas Esperadas
- [ ] `diagrams/` contém `.png` (imagens)
- [ ] `diagrams/` contém `.dot` (text, readable)
- [ ] `diagrams/` contém `.drawio` (ficheiros draw.io)

### Tamanhos Razoáveis
- [ ] `.png`: 50-300 KB
- [ ] `.dot`: 5-20 KB
- [ ] `.drawio`: 50-200 KB

### Abrir em Draw.io
- [ ] Clique em ficheiro `.drawio` no Explorer
- [ ] Abre-se Draw.io integrado (não navegador)
- [ ] Diagrama visível e editável

---

## 📚 Documentação

### Ficheiros Lidos
- [ ] README.md lido
- [ ] docs/INDEX.md lido
- [ ] docs/agent.md seção relevante lida
- [ ] docs/devcontainer-setup.md lido (primeira vez)

### Compreensão
- [ ] Entende fluxo: Python → GraphViz → PNG/DOT → DRAWIO
- [ ] Sabe onde executar comandos (terminal integrado)
- [ ] Sabe como editar diagramas (Draw.io)
- [ ] Sabe como criar novo script (docs/creating-scripts.md)

---

## 🔄 Operações Diárias

### Antes de Começar
- [ ] Docker Desktop em execução
- [ ] VS Code aberto com projeto
- [ ] Container aberto (indicador verde no canto inferior)
- [ ] Terminal integrado pronto

### Executar Script
```bash
# [ ] Navegar para pasta (se necessário)
cd /workspace

# [ ] Executar script
python scripts/seu_script.py

# [ ] Verificar saída
ls diagrams/ | grep seu_script
```

### Editar Diagrama
- [ ] Clique no `.drawio` no Explorer
- [ ] Edite no Draw.io
- [ ] `Ctrl+S` para guardar
- [ ] Ficheiro atualiza-se

### Adicionar ao Git
```bash
# [ ] Adicionar ficheiros DOT (texto, versionável)
git add diagrams/*.dot docs/

# [ ] Ignorar PNG e DRAWIO (grandes, gerados)
git status  # confirmar que *.png e *.drawio estão em .gitignore
```

---

## 🐛 Troubleshooting Rápido

### Container Não Inicia
- [ ] Docker Desktop em execução? `docker ps`
- [ ] Reconstruir? `Dev Containers: Rebuild Container`
- [ ] Tem espaço? `docker system prune -a`

### "Command not found: python"
- [ ] Dentro do container? (indicador inferior esquerdo)
- [ ] Reabrir? `Dev Containers: Reopen in Container`

### "Module not found: diagrams"
- [ ] `pip install -e .` executado?
- [ ] Reexecutar: `pip install -e .`

### GraphViz Não Encontrado
- [ ] Dentro do container? (não deve acontecer)
- [ ] Reconstruir container
- [ ] `apt-get install graphviz`

### Draw.io Não Abre
- [ ] Extensão instalada? `hediet.vscode-drawio`
- [ ] Ficheiro é `.drawio`? (não `.dot`)
- [ ] Clicar com botão direito → "Open with Draw.io"

---

## 📊 Métricas de Saúde

### Espaço em Disco
```bash
# Típico: 500MB-2GB para container
docker system df
```

### Performance
- [ ] Container inicia em <30s (após primeira build)
- [ ] Script executa em <5s (sem GraphViz delays)
- [ ] DRAWIO abre em <2s

### Logs
- [ ] Terminal mostra saída clara (sem warnings críticos)
- [ ] `pip install -e .` sem erros
- [ ] Scripts terminam com `✓` ou sem erro

---

## 🎓 Conhecimento Esperado

- [ ] Compreender estrutura do projeto
- [ ] Executar scripts Python
- [ ] Editar diagramas em Draw.io
- [ ] Usar git (adicionar/commit ficheiros)
- [ ] Ler mensagens de erro Python
- [ ] Navegar documentação

---

## 📋 Antes de Fazer Commit

```bash
# [ ] Verificar status
git status

# [ ] Adicionar ficheiros apropriados
git add docs/ .devcontainer/ scripts/ pyproject.toml

# [ ] Ignorar saídas (verificar .gitignore)
# diagrams/*.png
# diagrams/*.drawio

# [ ] Manter DOT (versionável)
git add diagrams/*.dot

# [ ] Verificar diff
git diff --cached

# [ ] Commit
git commit -m "Atualizar diagramas e documentação"
```

---

## ✨ Primeira Execução Completa

Checklist para primeira execução bem-sucedida:

1. [ ] Projeto aberto em VS Code
2. [ ] Container em execução
3. [ ] Terminal integrado aberto
4. [ ] Pasta Python scripts verifica-se:
   ```bash
   python scripts/seu_script.py
   ```
5. [ ] Saída verificada:
   ```bash
   ls diagrams/
   ```
6. [ ] Diagrama aberto em Draw.io:
   - Clique no `.drawio` → Abre Draw.io
7. [ ] Edição testada:
   - Adicione node no Draw.io
   - `Ctrl+S` para guardar
   - Ficheiro `.drawio` atualiza
8. [ ] Ficheiros no git:
   ```bash
   git add diagrams/*.dot
   git add docs/
   git commit -m "Initial diagrams"
   git push
   ```

---

## 🏁 Pronto!

Se todos os itens estão ✅, o projeto está configurado e pronto para:
- ✅ Gerar novos diagramas
- ✅ Analisar Infrastructure-as-Code
- ✅ Editar diagramas
- ✅ Compartilhar com equipa
- ✅ Versioná-los em git

---

## 📞 Se Algo Não Funcionar

1. Procure em [docs/INDEX.md](INDEX.md)
2. Verifique [docs/agent.md#resolução-de-problemas](agent.md#resolução-de-problemas)
3. Tente: `Dev Containers: Rebuild Container`
4. Procure logs: `python script.py 2>&1`

---

**Checklist Versão**: 1.0  
**Última Atualização**: Dezembro 2025
