# 🔄 Migração para Dev Container

Resumo da adaptação das instruções do projeto para usar **Dev Container** em vez de ambiente local virtual.

---

## 📝 Resumo das Mudanças

### Antes (Ambiente Local)
- ✗ Python venv manual em `C:\...\venv`
- ✗ GraphViz instalado separadamente no Windows
- ✗ PATH manual necessário (`$env:PATH += "C:\Program Files\Graphviz\bin"`)
- ✗ Configuração dependente do SO (Windows/Mac/Linux)
- ✗ MSVC Build Tools necessário (pygraphviz complexo)

### Depois (Dev Container)
- ✓ Python 3.13 em container Docker
- ✓ GraphViz pré-instalado automaticamente
- ✓ Sem configuração de PATH necessária
- ✓ Ambiente consistente em qualquer OS
- ✓ Setup completamente automático

---

## 🔄 Ficheiros Modificados

### `.devcontainer/devcontainer.json`
**Antes**: Usava Python image genérica com instalação manual  
**Depois**: 
- Usar Python 3.13 imagem oficial
- Instalar GraphViz automaticamente
- Instalar extensões VS Code recomendadas
- Executar `pip install -e .` automaticamente

### `docs/agent.md` - Completamente Reescrito
**Secções Principais Alteradas**:
1. **Configuração do Ambiente** → Agora focado em Dev Container
2. **Estrutura de Ficheiros** → Removido referências a diretórios Windows específicos
3. **Fluxo de Trabalho** → Simplificado, sem necessidade de PATH
4. **Troubleshooting** → Novos problemas Docker, menos problemas de PATH

### `README.md` - Totalmente Reescrito
- Foco em Dev Container como método recomendado
- Quickstart simplificado
- Links para documentação nova

### `.gitignore` - Expandido
- Adicionar padrões Python mais completos
- Manter `.dot` versionável, ignorar `.png` e `.drawio`

---

## 📚 Ficheiros de Documentação Novos

### 1. `docs/INDEX.md`
**Propósito**: Índice central de documentação  
**Conteúdo**:
- Índice estruturado de todos os docs
- Guias por tarefa
- Busca por tópico
- FAQ

### 2. `docs/devcontainer-setup.md`
**Propósito**: Guia detalhado de Dev Container  
**Conteúdo**:
- O que é Dev Container
- Requisitos pré-requisitos
- Primeira inicialização
- Uso diário
- Troubleshooting Docker
- Dicas e truques

### 3. `docs/quick-commands.md`
**Propósito**: Referência rápida de comandos  
**Conteúdo**:
- Iniciação e setup
- Gerar diagramas
- Converter formatos
- Limpeza
- Troubleshooting rápido
- Atalhos VS Code

### 4. `docs/creating-scripts.md`
**Propósito**: Guia para criar novos scripts  
**Conteúdo**:
- Estrutura básica
- Padrões comuns
- Ícones disponíveis
- Atributos de estilo
- Análise de IaC
- Debug e otimização
- Checklist

### 5. `docs/CHECKLIST.md`
**Propósito**: Verificação passo-a-passo de setup  
**Conteúdo**:
- Setup inicial
- Verificação de dependências
- Verificação de estrutura
- Testes de funcionalidade
- Operações diárias
- Troubleshooting rápido
- Métricas de saúde

---

## 🎯 Benefícios da Migração

| Aspecto | Antes | Depois |
|--------|-------|--------|
| **Setup** | 30+ min manual | 5 min automático |
| **GraphViz** | Instalação separada + PATH | Pré-instalado |
| **Consistência** | Varia por máquina | 100% idêntico |
| **Onboarding** | Muitos passos | Um clique |
| **OS** | Específico Windows | Qualquer OS |
| **Limpeza** | Remover venv manualmente | Deletar container |
| **Python Updates** | Refazer venv | Rebuild container |

---

## 📋 Checklist de Migração

- [x] Reescrever `agent.md` para Dev Container
- [x] Atualizar `devcontainer.json`
- [x] Criar `devcontainer-setup.md`
- [x] Criar `quick-commands.md`
- [x] Criar `creating-scripts.md`
- [x] Criar `INDEX.md` (índice)
- [x] Criar `CHECKLIST.md` (verificação)
- [x] Reescrever `README.md`
- [x] Expandir `.gitignore`
- [x] Remover referências a venv local
- [x] Documentar troubleshooting Docker

---

## 🚀 Próximos Passos para Utilizador

1. **Abrir em Dev Container**
   - Clique "Reopen in Container" ou `Ctrl+Shift+P` → "Dev Containers: Reopen in Container"
   - Aguarde 3-5 minutos na primeira vez

2. **Ler Documentação Essencial**
   - [docs/INDEX.md](INDEX.md) - Visão geral de documentação
   - [docs/devcontainer-setup.md](devcontainer-setup.md) - Se tiver dúvidas com Docker

3. **Testar Setup**
   - Abra terminal integrado (Ctrl+`)
   - Execute: `python --version` (deve mostrar 3.13)
   - Execute: `which dot` (deve mostrar /usr/bin/dot)

4. **Executar Exemplo**
   - `python scripts/contoso_architecture.py`
   - Verificar: `ls diagrams/`

5. **Editar em Draw.io**
   - Clique em `diagrams/contoso_architecture.drawio`
   - Edite normalmente

---

## 🔍 Comparação: Instruções Antigas vs Novas

### Ativar Ambiente
**Antes**:
```powershell
cd "C:\Shelly\Youtube\Azure AI\Arch-diag\Arch_Diagrams"
python -m venv venv
.\venv\Scripts\Activate.ps1
$env:GRAPHVIZ_DIR = "C:\Program Files\Graphviz"
pip install --config-settings="--global-option=build_ext" ...
```

**Depois**:
```bash
# Automaticamente dentro do container
# Nenhum comando necessário!
python scripts/seu_script.py
```

### Instalar Dependências
**Antes**:
```powershell
pip install diagrams graphviz graphviz2drawio
# (Requires manual GraphViz path config)
```

**Depois**:
```bash
# Automático no build do container
# Ou adicione a pyproject.toml e execute:
pip install -e .
```

### Executar Script
**Antes**:
```powershell
$env:PATH += ";C:\Program Files\Graphviz\bin"
python contoso_architecture.py
```

**Depois**:
```bash
python scripts/contoso_architecture.py
```

---

## 📚 Documentação Correlata

- `agent.md` - Instruções completas (reescrito)
- `devcontainer-setup.md` - Setup Dev Container (novo)
- `creating-scripts.md` - Criar scripts (novo)
- `quick-commands.md` - Referência rápida (novo)
- `INDEX.md` - Índice de documentação (novo)
- `CHECKLIST.md` - Verificação de setup (novo)

---

## 🔄 Migração de Projetos Existentes

Se tem scripts antigos criados no ambiente local:

### Passo 1: Prepare Container
```bash
# Dentro do novo Dev Container
pip install -e .
```

### Passo 2: Mova Scripts
```bash
# Copiar scripts antigos para scripts/
cp old_scripts/*.py scripts/
```

### Passo 3: Teste
```bash
# Execute scripts antigos
python scripts/seu_script_antigo.py
```

### Passo 4: Atualize Paths se Necessário
Se scripts fazem referência a `C:\...` paths:
- Mudar para paths relativos
- Exemplo: `"diagrams/output.png"` em vez de caminho absoluto

---

## 🐛 Troubleshooting Comum na Migração

### "Docker não está instalado"
- Instale Docker Desktop from https://www.docker.com/products/docker-desktop
- Reinicie VS Code após instalação

### "Container não inicia"
1. Verifique se Docker está em execução
2. Tente: `Dev Containers: Rebuild Container`
3. Se problema persistir: `docker system prune -a`

### "Scripts antigos não funcionam"
- Verifique se estão em `scripts/` folder
- Tente: `python scripts/nome.py` (com "scripts/" prefix)
- Se imports falharem: `pip install -e .`

### "Extensões VS Code não instalam"
- Espere que container termine de construir
- Tente: `Dev Containers: Rebuild Container`

---

## ✅ Validação da Migração

Verificar se migração foi bem-sucedida:

```bash
# Dentro do Dev Container:

# 1. Python versão correta?
python --version  # deve ser 3.13.x

# 2. Dependências instaladas?
pip list | grep diagrams

# 3. GraphViz funcionando?
dot -V

# 4. Script executa?
python scripts/contoso_architecture.py

# 5. Saída gerada?
ls diagrams/
```

Se todos acima funcionam ✓, migração bem-sucedida!

---

## 📞 Suporte

Se encontrar problema durante migração:

1. Verifique [docs/CHECKLIST.md](CHECKLIST.md)
2. Leia [docs/devcontainer-setup.md#troubleshooting](devcontainer-setup.md#troubleshooting)
3. Procure em [docs/INDEX.md#-perguntas-frequentes](INDEX.md#-perguntas-frequentes)

---

**Versão de Migração**: 1.0  
**Data**: Dezembro 2025  
**Status**: ✅ Completo
