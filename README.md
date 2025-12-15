# Azure Architecture Diagrams

Gere automaticamente diagramas de arquitetura Azure a partir de Infrastructure-as-Code (Terraform, Bicep, modelos ARM).

## 🚀 Quickstart

### Com Dev Container (Recomendado)
1. Abra o projeto no VS Code
2. Clique em "Reopen in Container" ou use `Ctrl+Shift+P` → "Dev Containers: Reopen in Container"
3. Aguarde ~2-5 minutos (primeira vez)
4. Pronto! Terminal integrado já tem Python, GraphViz e dependências

```bash
# Executar um script de exemplo
python scripts/contoso_architecture.py

# Verificar saída
ls diagrams/
```

### Sem Dev Container (Setup Manual)
Veja [agent.md](docs/agent.md) seção "Configuração do Ambiente" para instruções detalhadas.

---

## 📋 Documentação

- **[agent.md](docs/agent.md)** - Instruções completas do agente (geração, análise, troubleshooting)
- **[devcontainer-setup.md](docs/devcontainer-setup.md)** - Guia detalhado do Dev Container
- **[instructions.md](docs/instructions.md)** - Instruções específicas dos scripts

---

## 📁 Estrutura do Projeto

```
arch-diagrams/
├── .devcontainer/              # Configuração Docker para dev container
│   └── devcontainer.json       # Definição do ambiente
├── scripts/                    # Scripts Python para gerar diagramas
│   ├── contoso_architecture.py
│   ├── terraform_to_diagram.py
│   ├── bicep_lab01_diagram.py
│   └── arm_iis_sql_diagram.py
├── diagrams/                   # Diretório de saída (PNG, DOT, DRAWIO)
├── docs/                       # Documentação
│   ├── agent.md
│   ├── devcontainer-setup.md
│   └── instructions.md
├── pyproject.toml              # Dependências do projeto
└── README.md                   # Este ficheiro
```

---

## ⚡ Fluxo Rápido

### Gerar Diagrama
```bash
python scripts/contoso_architecture.py
```

### Editar Diagrama
1. Abra `diagrams/contoso_architecture.drawio` no VS Code
2. Usa-se o Draw.io integrado (extensão `hediet.vscode-drawio`)
3. Salve e ficheiro atualiza-se

### Analisar Infrastructure-as-Code
```bash
# Terraform
python scripts/terraform_to_diagram.py "path/to/main.tf" "nome_projeto"

# Modelo ARM
python scripts/arm_iis_sql_diagram.py

# Bicep
python scripts/bicep_lab01_diagram.py
```

---

## 🔧 Dependências

Gerenciadas automaticamente pelo dev container:

```
diagrams>=0.25.1
graphviz>=0.20.3
graphviz2drawio>=1.1.0
puremagic>=1.30
svg-path>=7.0
```

Para adicionar novas dependências, edite `pyproject.toml` e execute:
```bash
pip install -e .
```

---

## 🐛 Troubleshooting

### Dev Container não inicia?
```powershell
# Certifique-se Docker Desktop está em execução
docker ps

# Reconstrua o container
# VS Code → Palette → "Dev Containers: Rebuild Container"
```

### Comando não encontrado?
- Confirme que está dentro do container (canto inferior esquerdo do VS Code)
- Se não, use "Dev Containers: Reopen in Container"

### GraphViz não encontrado?
Dentro do dev container, GraphViz está pré-instalado. Se erro persistir:
```bash
pip install -e .
```

Veja [troubleshooting completo](docs/agent.md#resolução-de-problemas) em agent.md.

---

## 📚 Exemplos

### Contoso Architecture (Manual)
Diagrama completo com VNet, subnets, App Gateway, Service Bus, etc.
```bash
python scripts/contoso_architecture.py
# Saída: diagrams/contoso_architecture.{png,dot,drawio}
```

### PDARC (Planos MEC) – Diagramas
Gere os diagramas que explicam o conteúdo do PDARC:

```bash
# 1) Arquitetura de Referência (Azure, camadas e conexões)
python scripts/pdarc_reference_architecture.py

# 2) Cenário de Sistemas e Integrações (Landscape)
python scripts/pdarc_system_landscape.py

# 3) Fluxo de Inscrição ProUni (integrações principais)
python scripts/pdarc_integration_flow_prouni.py

# 4) Modelo de Dados Corporativo & SoR
python scripts/pdarc_data_model_corporate.py
```

Saída em: `diagrams/pdarc_*.{png,dot,drawio}`

### Demo Terraform (Auto-análise)
Analisa automaticamente ficheiro `.tf` e gera diagrama:
```bash
python scripts/terraform_to_diagram.py "terraform-demo/main.tf" "sc_demo"
```

### IIS + SQL 3 Camadas (ARM/Bicep)
Gera arquitetura balanceador → VMs IIS → SQL:
```bash
python scripts/arm_iis_sql_diagram.py
```

---

## 🎨 Codificação por Cores

Cada camada tem uma cor distinta:
- **Frontend**: Azul claro (#E3F2FD)
- **Banco de Dados**: Laranja claro (#FFF3E0)
- **Balanceador de Carga**: Roxo claro (#F3E5F5)
- **Availability Set**: Verde claro (#E8F5E9)

---

## 🔗 Recursos Externos

- [diagrams.mingrammer.com](https://diagrams.mingrammer.com/) - Documentação Diagrams
- [draw.io](https://www.draw.io/) - Editor de diagramas
- [GraphViz](https://graphviz.org/) - Visualização de gráficos

---

## 📝 Licença

[Especifique licença aqui]

---

## 💡 Dicas

1. **Gere primeiro, refine depois**: Use scripts para gerar 95%, depois polir em draw.io
2. **Controle de versão**: Ficheiros `.dot` são texto, excelentes para git diffs
3. **Rótulos**: Adicione labels às arestas (conexões) para clareza
4. **Clusters**: Use clusters para agrupar recursos relacionados

---

## 🤝 Contribuir

[Instruções para contribuir]

---

**Última atualização**: Dezembro 2025 | **Python**: 3.13 | **GraphViz**: 14.0+
