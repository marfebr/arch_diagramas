# 🗺️ Mapa Visual do Projeto

Navegação visual rápida para encontrar o que precisa.

---

## 🎯 "Preciso de..." → "Leia isto"

```
┌─ Sou NOVO no projeto
│  └─ Leia: README.md → docs/INDEX.md → docs/devcontainer-setup.md
│
├─ Preciso COMEÇAR RÁPIDO
│  └─ Leia: README.md (Quickstart) → docs/quick-commands.md
│
├─ Preciso GERAR UM DIAGRAMA
│  ├─ Usando script existente?
│  │  └─ Leia: docs/quick-commands.md → docs/agent.md
│  │
│  └─ Criar script novo?
│     └─ Leia: docs/creating-scripts.md
│
├─ Tenho TERRAFORM/BICEP/ARM
│  └─ Leia: docs/agent.md#análise-de-infrastructure-as-code
│     └─ Depois: docs/creating-scripts.md#análise-de-infrastructure-as-code
│
├─ Preciso EDITAR DIAGRAMA
│  └─ Leia: docs/quick-commands.md#-editar-em-drawio
│
├─ Dev Container NÃO FUNCIONA
│  └─ Leia: docs/devcontainer-setup.md#troubleshooting
│     └─ OU: docs/CHECKLIST.md#-troubleshooting-rápido
│
├─ Preciso ADICIONAR DEPENDÊNCIA
│  └─ Leia: docs/quick-commands.md#-gerir-dependências
│
├─ Quero ENTENDER O PROJETO
│  └─ Leia: docs/agent.md (completo)
│
└─ Tenho DÚVIDA NÃO LISTADA
   └─ Leia: docs/INDEX.md#-perguntas-frequentes
```

---

## 📂 Estrutura de Ficheiros Importante

```
arch-diagrams/
│
├── 📄 README.md                    # ⭐ COMECE AQUI
├── pyproject.toml                 # Dependências
├── .devcontainer/
│   └── devcontainer.json          # Config Docker
│
├── 📁 docs/                        # DOCUMENTAÇÃO
│   ├── 📘 INDEX.md                # 👈 Índice central
│   ├── 📘 agent.md                # Instruções completas
│   ├── 📘 devcontainer-setup.md   # Setup Docker
│   ├── 📘 quick-commands.md       # Comandos rápidos
│   ├── 📘 creating-scripts.md     # Criar scripts
│   ├── 📘 CHECKLIST.md            # Verificação
│   ├── 📘 MIGRATION.md            # Resumo migração
│   └── 📘 instructions.md         # Scripts específicos
│
├── 📁 diagrams/                    # Saídas geradas
│   ├── *.png                       # Imagens (ignore em git)
│   ├── *.dot                       # GraphViz (version control!)
│   └── *.drawio                    # Draw.io editable (ignore em git)
│
└── 📁 scripts/                     # Python scripts
    ├── seu_script.py              # Adicione seus scripts aqui
    └── contoso_architecture.py    # Exemplo
```

---

## 🚀 Fluxo de Uso Típico

### Dia 1: Setup
```
VS Code Open
    ↓
"Reopen in Container" Click
    ↓
Aguarde ~5 min
    ↓
Terminal: python --version ✓
    ↓
PRONTO! ✅
```

### Dia 2+: Gerar Diagrama
```
Terminal: python scripts/seu_script.py
    ↓
Verificar: ls diagrams/seu_script.*
    ↓
Clique em seu_script.drawio
    ↓
Draw.io abre ✅
    ↓
Edite e salve
    ↓
git add diagrams/seu_script.dot
    ↓
git commit
```

---

## 📚 Documentação por Necessidade

### 🟢 Setup (Primeira Vez)
```
👉 README.md (Quickstart)
   ↓
👉 docs/devcontainer-setup.md
   ↓
👉 docs/CHECKLIST.md (Validar)
```

### 🟡 Usar (Diário)
```
👉 docs/quick-commands.md (Lookup rápido)
   ↓
👉 Terminal execute comando
```

### 🟠 Criar/Estender
```
👉 docs/creating-scripts.md
   ↓
👉 Copie template
   ↓
👉 Customize
   ↓
👉 Teste: python scripts/seu_script.py
```

### 🔴 Debugar/Troubleshoot
```
👉 docs/CHECKLIST.md (Quick check)
   ↓
👉 docs/agent.md#resolução-de-problemas
   ↓
👉 docs/devcontainer-setup.md#troubleshooting
```

---

## 🎓 Documentação Detalhada

```
AGENT.MD (Completo)
├── Configuração do Ambiente
│   ├── Dev Container Quickstart
│   ├── Docker requisitos
│   └── Python 3.13
├── Estrutura de Ficheiros
├── Fluxo de Trabalho
├── Análise de Infrastructure-as-Code
│   ├── Terraform
│   ├── Bicep
│   └── Modelo ARM
├── Codificação por Cores
├── Importações de Ícones Azure
├── Resolução de Problemas
├── Exemplos de Diagramas
└── Princípios Principais

DEVCONTAINER-SETUP.MD
├── O que é Dev Container
├── Requisitos
├── Primeira Inicialização
├── Uso Diário
├── Troubleshooting Docker
├── Gerenciar Containers
└── Dicas e Truques

QUICK-COMMANDS.MD
├── Iniciação
├── Gerar Diagramas
├── Converter Formatos
├── Editar em Draw.io
├── Limpeza
├── Troubleshooting Rápido
├── Gerir Dependências
├── Atalhos VS Code
└── Exemplos de Scripts

CREATING-SCRIPTS.MD
├── Estrutura Básica
├── Padrões Comuns
├── Ícones Disponíveis
├── Atributos de Estilo
├── Análise de IaC
├── Debug e Otimização
├── Melhorias Progressivas
└── Checklist

CHECKLIST.MD
├── Setup Inicial
├── Dependências
├── Estrutura de Ficheiros
├── Testes de Funcionalidade
├── Verificação Visual
├── Documentação
├── Operações Diárias
├── Troubleshooting
└── Métricas de Saúde
```

---

## 🔗 Links Cruzados Principais

| De | Para | Motivo |
|----|------|--------|
| README.md | docs/INDEX.md | Índice de documentação |
| README.md | docs/devcontainer-setup.md | Setup Docker detalhado |
| README.md | docs/quick-commands.md | Comandos rápidos |
| INDEX.md | Todos os docs | Navegação central |
| agent.md | creating-scripts.md | Criar novo script |
| agent.md | devcontainer-setup.md | Problemas Docker |
| quick-commands.md | creating-scripts.md | Template script |
| CHECKLIST.md | agent.md#resolução | Troubleshooting |
| CHECKLIST.md | devcontainer-setup.md | Docker issues |

---

## 🎯 Roadmap de Leitura Recomendado

### Utilizador Novo (1h)
```
1. README.md (5 min)
2. docs/INDEX.md (10 min)
3. docs/devcontainer-setup.md (20 min)
4. docs/quick-commands.md (15 min)
5. Test: python scripts/contoso_architecture.py (10 min)
```

### Criador de Scripts (2h)
```
1. README.md + docs/INDEX.md (15 min)
2. docs/creating-scripts.md (45 min)
3. docs/agent.md - ícones section (30 min)
4. Create script (30 min)
```

### Troubleshooter (30 min)
```
1. docs/CHECKLIST.md (10 min)
2. docs/agent.md#resolução (10 min)
3. docs/devcontainer-setup.md#troubleshoot (10 min)
```

---

## 📱 Atalhos Rápidos (Memorizar)

| Necessidade | Atalho Ficheiro |
|------------|-----------------|
| Índice | docs/INDEX.md |
| Início | README.md |
| Comandos | docs/quick-commands.md |
| Scripts | docs/creating-scripts.md |
| Docker | docs/devcontainer-setup.md |
| Setup OK? | docs/CHECKLIST.md |
| Completo | docs/agent.md |

---

## 🎨 Ícones de Status

| Ícone | Significado |
|-------|------------|
| ✅ | Completo/Pronto |
| 🔄 | Em progresso/Migração |
| ⏳ | Em breve/Não priorizado |
| ❌ | Descontinuado/Não use |
| 👉 | Clique aqui/Comece por aqui |
| ⭐ | Importante/Recomendado |

---

## 📊 Estatísticas de Documentação

| Métrica | Valor |
|---------|-------|
| Docs criados | 6 novos |
| Docs atualizados | 3 |
| Total de docs | 9 |
| Linhas de documentação | ~3000+ |
| Exemplos de código | 50+ |
| Ícones Azure documentados | 30+ |
| Troubleshooting items | 20+ |

---

## 🌐 Acesso à Documentação

```
VS Code
├── Ficheiros Explorer
│   └── docs/
│       ├── INDEX.md ← COMECE AQUI
│       ├── agent.md
│       ├── devcontainer-setup.md
│       ├── quick-commands.md
│       ├── creating-scripts.md
│       ├── CHECKLIST.md
│       └── ... mais
│
└── ou Use Ctrl+P: "docs/INDEX.md"
```

---

## 💡 Dicas de Navegação

1. **Procure termos em INDEX.md** → Vai encontrar direção
2. **Links internos funcionam** → Clique para navegar
3. **Ctrl+F para buscar** → Procure em cada doc
4. **README.md é ponto de entrada** → Comece por lá
5. **CHECKLIST.md resolve dúvidas** → Use como guia

---

## 🏁 Conclusão

Tem documentação para:
- ✅ Setup (primeira vez)
- ✅ Uso diário (operações)
- ✅ Criar novo (desenvolvimento)
- ✅ Debugar (troubleshooting)
- ✅ Aprender (conceitos)

**Próximo passo**: Abra [README.md](../README.md) ou [docs/INDEX.md](INDEX.md)

---

**Última atualização**: Dezembro 2025
