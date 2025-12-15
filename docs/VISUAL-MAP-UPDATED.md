# 🗺️ Mapa Visual de Funcionalidades

Visualização das novas funcionalidades adicionadas ao projeto.

---

## 📊 Arquitetura de Entrada de Dados

```
┌─────────────────────────────────────────────────────────────────┐
│                      FONTES DE ENTRADA                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  📁 Arquivo Local          📦 Repositório Git        💬 Texto  │
│  ├─ Terraform             ├─ Clone remoto          ├─ YAML    │
│  ├─ CloudFormation        ├─ Análise recursiva     ├─ ASCII   │
│  ├─ Bicep                 ├─ Auto-detect           ├─ Markdown│
│  ├─ ARM                   └─ Group by provider     └─ Natural │
│  ├─ Pulumi                                            Language │
│  └─ K8s                                                         │
│                                                                 │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│              DETECÇÃO AUTOMÁTICA DE CONTEXTO                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  🔍 Provedor          🔍 Tipo de IaC      🔍 Componentes     │
│  • Prefixo recurso    • Extensão arquivo  • Via keywords      │
│  • Keywords           • Conteúdo          • Parse estrutura   │
│  • Config explícita   • Função             • Natural language  │
│                                                                 │
│  ✅ Azure            ✅ Terraform        ✅ Load Balancer   │
│  ✅ AWS              ✅ CloudFormation   ✅ Database         │
│  ✅ GCP              ✅ Bicep            ✅ Storage          │
│  ✅ On-Premises      ✅ ARM              ✅ Compute          │
│  ✅ Híbrido          ✅ Pulumi           ✅ Network          │
│                       ✅ Kubernetes              │
│                       ✅ Docker              │
│                                                                 │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│              MAPEAMENTO PARA ÍCONES (Diagrams)                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  🔷 Azure Icons       🟠 AWS Icons        🔵 GCP Icons      │
│  ├─ VM                ├─ EC2              ├─ Compute Engine  │
│  ├─ App Service       ├─ Lambda           ├─ GKE             │
│  ├─ Function App      ├─ RDS              ├─ Cloud SQL       │
│  ├─ CosmosDB          ├─ S3               ├─ BigQuery        │
│  ├─ Storage           ├─ SQS              └─ Cloud Storage   │
│  ├─ SQL DB            ├─ ALB                                  │
│  ├─ VNet              └─ CloudWatch       🖥️ On-Prem       │
│  ├─ Load Balancer                        ├─ Docker          │
│  └─ Key Vault         + 20 outros          ├─ Kubernetes     │
│                                            ├─ PostgreSQL     │
│  + 15 outros          + 25 outros         └─ + 15 outros    │
│                                                                 │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│         RENDERIZAÇÃO (GraphViz + Diagrams Library)              │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  📐 Layout Automático     🎨 Cores Codificadas               │
│  • Ortho splines         • Frontend: Azul                     │
│  • Node spacing          • Backend: Roxo                      │
│  • Rank separation       • Database: Laranja                  │
│  • Clusters             • Storage: Verde                     │
│  • Direction (TB/LR)    • Network: Rosa                      │
│                                                                 │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                      SAÍDA MÚLTIPLA                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  🖼️  PNG               📝 DOT               ✏️  DRAWIO       │
│  • Imagem estática    • Código fonte       • Editável        │
│  • 100-300 KB         • Versionável (git)  • Draw.io         │
│  • Apresentações      • Diffs claros       • Refinamento     │
│  • Screenshots        • Reproduz           • Anotações       │
│                         exatamente                           │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🌐 Matriz de Suporte: Entrada × Provedor

|  | **Azure** | **AWS** | **GCP** | **OnPrem** | **Híbrido** |
|---|:---:|:---:|:---:|:---:|:---:|
| **Terraform** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **CloudFormation** | ❌ | ✅ | ❌ | ❌ | ⚠️ |
| **Bicep** | ✅ | ❌ | ❌ | ❌ | ❌ |
| **ARM** | ✅ | ❌ | ❌ | ❌ | ❌ |
| **Pulumi** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Kubernetes** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Git (Auto)** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Texto (YAML)** | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## 📄 Mapa de Documentação

```
┌─────────────────────────────────────────────────────────────────┐
│              ÍNDICE CENTRAL (INDEX.md)                          │
│                                                                 │
│  Guia de: O que ler quando, navegação, FAQ                     │
└────┬───────────────┬───────────────┬────────────┬──────────────┘
     │               │               │            │
     ▼               ▼               ▼            ▼
┌──────────┐  ┌────────────┐  ┌──────────┐  ┌──────────────┐
│ agent.md │  │ MULTI-...  │  │ GIT-...  │  │ DevContainer│
│          │  │ CLOUD.md   │  │ TEXT.md  │  │ setup.md    │
│ Principal│  │ (500 lin)  │  │ (400 lin)│  │             │
│ (300 lin)│  │            │  │          │  │  Docker     │
└────┬─────┘  └────────────┘  └──────────┘  └──────────────┘
     │
     └─────────┬───────────────────┬──────────────┬────────────┐
               │                   │              │            │
               ▼                   ▼              ▼            ▼
          ┌─────────┐      ┌────────────┐  ┌──────────┐  ┌───────┐
          │ creating│      │ NOVAS-...  │  │ MIGRATION│  │ others│
          │scripts. │      │ FUNCIONA.. │  │ .md      │  │ .md   │
          │ md      │      │ LIDADES.md │  │          │  │       │
          └─────────┘      └────────────┘  └──────────┘  └───────┘
```

---

## 🎯 Fluxo de Decisão: Qual Formato Usar?

```
                    ┌─ Tenho arquivo IaC?
                    │
         ┌──────────┴──────────┐
         │                     │
        SIM                   NÃO
         │                     │
         ▼                     ▼ Tenho repositório Git?
    Qual tipo?
    │                      ┌──────────┐
    ├─ Terraform ──┐       │          │
    ├─ ARM ────┐   │      SIM        NÃO
    ├─ Bicep ──┤───┼──→   │          │
    ├─ CloudFmt│   │       │          ▼
    └─ Pulumi ─┘   │       │      Tenho descrição?
                   │       │       │
                   │       ▼ Git analysis │
                   │           ├─ YAML ────┐
                   │           ├─ Markdown │  Use
                   ▼           ├─ Texto    ├→ text_to_
          terraform_        └─ ASCII ────┘   diagram.py
          to_diagram.py
                          git_repo_
                          to_diagram.py
```

---

## 🔄 Fluxo de Análise por Tipo

### Terraform Analysis
```
main.tf
  │
  ├─ Parse blocks: resource "type" "name"
  │
  ├─ Detecção provider:
  │  ├─ azurerm_* → AZURE
  │  ├─ aws_* → AWS
  │  ├─ google_* → GCP
  │  └─ proxmox_*/vsphere_* → ONPREM
  │
  ├─ Extrair relationships:
  │  ├─ depends_on
  │  ├─ resource refs
  │  └─ data sources
  │
  └─ Gerar diagrama
```

### Git Analysis
```
repository/
  │
  ├─ Find IaC files:
  │  ├─ *.tf (Terraform)
  │  ├─ *.bicep (Bicep)
  │  ├─ template*.yaml (CloudFormation)
  │  ├─ Pulumi.yaml
  │  ├─ *.yaml (Kubernetes)
  │  └─ docker-compose.yml
  │
  ├─ Auto-group by:
  │  ├─ Provider (se --group-by provider)
  │  ├─ Layer (se --group-by layer)
  │  └─ File (default)
  │
  └─ Gerar diagram(s)
```

### Text Analysis
```
architecture.yaml
  │
  ├─ Parse structure:
  │  ├─ components
  │  ├─ connections
  │  └─ layers
  │
  ├─ Extract keywords:
  │  ├─ Component names
  │  ├─ Count/instances
  │  └─ Provider hints
  │
  ├─ Map to icons:
  │  ├─ S3 → AWS::S3
  │  ├─ CosmosDB → Azure::CosmosDB
  │  └─ GKE → GCP::GKE
  │
  └─ Gerar diagrama
```

---

## 📈 Crescimento do Projeto

```
         Linhas de Código
         │
    3500 │                    ███ DEPOIS (v2.0)
    3000 │                    ███
    2500 │                    ███
    2000 │ ███ ANTES (v1.0)   ███
    1500 │ ███                ███
    1000 │ ███ ┌─────────────┐███
     500 │ ███ │ +1000 linhas│███
       0 └─────┴──────┬──────┴────
         V1.0        │    V2.0
                 (Dev Container +
                  Multi-Cloud +
                  Git + Texto)
```

---

## 🎓 Matriz de Conhecimento: O Que Cada Doc Ensina

|  | **agent.md** | **MULTI-CLOUD.md** | **GIT-AND-TEXT.md** | **creating-scripts.md** |
|---|:---:|:---:|:---:|:---:|
| **Multi-Cloud** | ✅ | ✅✅✅ | ✅ | ❌ |
| **Terraform** | ✅ | ✅✅ | ✅ | ❌ |
| **Git** | ✅ | ❌ | ✅✅✅ | ❌ |
| **Texto** | ✅ | ❌ | ✅✅✅ | ❌ |
| **Python Scripts** | ❌ | ❌ | ❌ | ✅✅✅ |
| **Ícones** | ✅ | ✅✅ | ❌ | ✅ |
| **Setup** | ✅ | ❌ | ❌ | ❌ |

---

## 🚀 Roteiro de Leitura Recomendado

### Utilizador Novo
```
1. README.md
   ↓ (5 min)
2. docs/INDEX.md
   ↓ (10 min)
3. docs/devcontainer-setup.md
   ↓ (15 min)
4. docs/agent.md (seções principais)
   ↓ (30 min)
PRONTO! ✅
```

### Utilizador Advanced (Multi-Cloud)
```
1. docs/INDEX.md
   ↓
2. docs/MULTI-CLOUD.md (completo)
   ↓
3. docs/agent.md (seções multi-cloud)
   ↓
4. docs/quick-commands.md (exemplos)
   ↓
PRONTO PARA TRABALHAR! ✅
```

### Developer (Criar Scripts)
```
1. docs/creating-scripts.md
   ↓
2. docs/agent.md (ícones)
   ↓
3. docs/quick-commands.md (troubleshoot)
   ↓
DESENVOLVENDO! ✅
```

---

## 🎯 Casos de Uso e Ficheiros Recomendados

| Caso de Uso | Ficheiro Principal | Links |
|---|---|---|
| **Gerar de Terraform** | agent.md | MULTI-CLOUD.md |
| **Gerar de Git** | GIT-AND-TEXT.md | quick-commands.md |
| **Gerar de Texto** | GIT-AND-TEXT.md | agent.md |
| **Multi-Cloud** | MULTI-CLOUD.md | agent.md, GIT-AND-TEXT.md |
| **Híbrido** | MULTI-CLOUD.md | agent.md |
| **Criar Script** | creating-scripts.md | agent.md |
| **Setup DevContainer** | devcontainer-setup.md | quick-commands.md |
| **Troubleshoot** | agent.md | devcontainer-setup.md, quick-commands.md |

---

## 💾 Ficheiros por Tamanho

```
agent.md (expandido)          ████████░░░░ 400 linhas
MULTI-CLOUD.md                ████████░░░░ 500 linhas
GIT-AND-TEXT.md               ██████░░░░░░ 400 linhas
creating-scripts.md           █████░░░░░░░ 350 linhas
INDEX.md                       ████░░░░░░░░ 280 linhas
devcontainer-setup.md         ████░░░░░░░░ 280 linhas
quick-commands.md             ███░░░░░░░░░ 200 linhas
NOVAS-FUNCIONALIDADES.md      ███░░░░░░░░░ 200 linhas
CHECKLIST.md                  ██░░░░░░░░░░ 150 linhas
SUMARIO-FINAL.md              ██░░░░░░░░░░ 150 linhas
```

---

## ✨ Recursos Únicos

```
🌟 Auto-Detect Provedor
   Terraform → Detecta Azure/AWS/GCP/OnPrem automaticamente

🌟 Git Analysis
   Repositório → Encontra IaC, analisa estrutura, gera diagramas

🌟 Natural Language
   Texto → Parse componentes, infer relacionamentos, desenha diagrama

🌟 Multi-Cloud
   Múltiplos provedores → Um diagrama ou separados por provedor

🌟 Agrupamento Inteligente
   Por provider, por camada, por serviço, ou tudo junto
```

---

**Última atualização**: Dezembro 2025  
**Versão**: 2.0
