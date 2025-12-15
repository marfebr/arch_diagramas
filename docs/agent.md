# Instruções do Agente: Geração de Diagramas de Arquitetura (Multi-Cloud)

## Visão Geral
Este espaço de trabalho contém ferramentas para gerar automaticamente diagramas de arquitetura a partir de múltiplas fontes:

- 🔷 **Infrastructure-as-Code**: Terraform, Bicep, CloudFormation, Pulumi, ARM
- 📥 **Repositórios Git**: Clone automático e análise de estrutura
- 💬 **Descrições em Texto**: Natural language, YAML, ASCII diagrams
- 🌐 **Múltiplos Provedores**: Azure, AWS, GCP, On-Premises, Híbrido
- 🎨 **Diagrama Editável**: Formato draw.io para refinamento manual

Os diagramas são criados usando a biblioteca `diagrams` do Python, renderizados com GraphViz e convertidos para formato draw.io editável.

**Ambiente**: Dev Container (Docker)

---

## Configuração do Ambiente com Dev Container

### Quickstart
1. Abra o projeto no VS Code
2. Clique em "Reopen in Container" (popup) ou use a Palette de Comandos: `Dev Containers: Reopen in Container`
3. Aguarde o build do container (primeira vez: ~3-5 minutos)
4. Ambiente pronto com Python 3.13, GraphViz e todas as dependências instaladas

### Estrutura de Ficheiros
```
.devcontainer/
├── devcontainer.json          # Configuração do Dev Container
├── Dockerfile                 # Imagem personalizada (GraphViz + Python)
└── requirements.txt           # Dependências Python (sync com pyproject.toml)
```

### Ficheiro de Configuração: `.devcontainer/devcontainer.json`
```json
{
  "name": "Azure Architecture Diagrams",
  "build": {
    "dockerfile": "Dockerfile",
    "context": ".."
  },
  "features": {
    "ghcr.io/devcontainers/features/github-cli:1": {},
    "ghcr.io/devcontainers/features/git:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "hediet.vscode-drawio",
        "ms-python.python",
        "ms-python.vscode-pylance",
        "charliermarsh.ruff"
      ],
      "settings": {
        "python.defaultInterpreterPath": "/usr/local/bin/python3",
        "python.formatting.provider": "none",
        "[python]": {
          "editor.defaultFormatter": "charliermarsh.ruff"
        }
      }
    }
  },
  "remoteEnv": {
    "GRAPHVIZ_BIN": "/usr/bin"
  },
  "postCreateCommand": "pip install -e .",
  "remoteUser": "vscode"
}
```

### Ficheiro: `.devcontainer/Dockerfile`
```dockerfile
FROM python:3.13-slim

# Instalar GraphViz e ferramentas de construção
RUN apt-get update && apt-get install -y \
    graphviz \
    graphviz-dev \
    build-essential \
    git \
    && rm -rf /var/lib/apt/lists/*

# Criar utilizador vscode
RUN useradd -m -s /bin/bash vscode

# Definir diretório de trabalho
WORKDIR /workspace
```

### Ambiente Python
- **Versão Python**: 3.13 (Alpine Linux slim)
- **Localização do Interpretador**: `/usr/local/bin/python3`
- **GraphViz**: Pré-instalado em `/usr/bin/` (sem configuração de PATH necessária)

### Dependências (via `pyproject.toml`)
```
diagrams>=0.25.1
graphviz>=0.20.3
graphviz2drawio>=1.1.0
puremagic>=1.30
svg-path>=7.0
```

### Extensões VS Code (Instaladas Automaticamente)
- **Draw.io**: `hediet.vscode-drawio` - Visualização/edição de arquivos .drawio
- **Python**: `ms-python.python` - Suporte Python
- **Pylance**: `ms-python.vscode-pylance` - IntelliSense avançado
- **Ruff**: `charliermarsh.ruff` - Linter/formatter Python

---

## Estrutura de Arquivos

```
arch-diagrams/
├── .devcontainer/                      # Configuração Dev Container
│   ├── devcontainer.json
│   ├── Dockerfile
│   └── requirements.txt
├── diagrams/                           # Diretório de saída para diagramas
│   ├── *.png                           # Saídas de imagem PNG
│   ├── *.dot                           # Arquivos de código-fonte GraphViz DOT
│   └── *.drawio                        # Arquivos draw.io editáveis
├── docs/
│   ├── agent.md                        # ESTE ARQUIVO - Instruções do Agente
│   └── instructions.md                 # Instruções de uso dos scripts
├── main.py                             # Script principal (entry point)
├── pyproject.toml                      # Definição de projeto e dependências
└── README.md                           # Documentação do projeto
```

### Repositórios Externos (Referência)
```
terraform-demo/                        # Demo Terraform com 19 recursos Azure
avm-bicep-labs/                        # Labs Bicep Azure Verified Modules
azure-quickstart-templates/            # Templates ARM/Bicep de início rápido do Azure
```

---

## Fluxo de Trabalho de Geração de Diagramas

### Processo Completo (3 Etapas)

#### Etapa 1: Criar Script de Diagrama Python
- Importar componentes Azure necessários de `diagrams.azure.*`
- Usar nomes de ícones corretos (por exemplo, `PublicIpAddresses` não `PublicIPAddresses`)
- Configurar atributos de gráfico para layout:
  ```python
  graph_attr = {
      "splines": "ortho",      # Linhas ortogonais
      "nodesep": "0.8",        # Espaçamento de nó
      "ranksep": "1.2",        # Espaçamento de linha
      "fontsize": "14",
      "bgcolor": "white",
      "pad": "0.5"
  }
  ```
- Usar Cluster para agrupamento lógico (VNets, Subnets, Grupos de Recursos)
- Definir cores de fundo diferentes para diferentes camadas/clusters
- Definir formato de saída: `outformat=["png", "dot"]`

#### Etapa 2: Executar dentro do Dev Container
**No VS Code (com Dev Container aberto):**
```bash
# Terminal integrado do VS Code (já dentro do container)
python <script_name>.py

# Exemplo:
python scripts/contoso_architecture.py
```

**GraphViz está disponível automaticamente** (sem necessidade de configurar PATH)

#### Etapa 3: Converter DOT para Draw.io
Isto acontece automaticamente no script usando:
```python
import subprocess

subprocess.run([
    "graphviz2drawio", 
    "diagrams/<name>.dot", 
    "-o", 
    "diagrams/<name>.drawio"
], check=True)
```

---

## Análise Multi-Nuvem e On-Premises

### 🔄 Detecção Automática de Contexto

O sistema detecta automaticamente:
- **Provedor de Cloud**: Azure, AWS, GCP, On-Premises, Híbrido
- **Tipo de IaC**: Terraform, Bicep, ARM, CloudFormation, Pulumi
- **Origem**: Arquivo local, repositório Git, URL
- **Linguagem**: Descrição em texto natural, diagrama ASCII, YAML

### Fluxos de Entrada Suportados

```python
# 1. Arquivo local
python generate_diagram.py --file "main.tf"

# 2. Repositório Git
python generate_diagram.py --repo "https://github.com/user/infra-repo.git" --path "terraform/"

# 3. Descrição em Texto
python generate_diagram.py --text "Web server -> Load Balancer -> Database cluster"

# 4. Arquivo de Contexto (YAML/JSON)
python generate_diagram.py --context "architecture.yaml"

# 5. Pasta Local
python generate_diagram.py --folder "infrastructure/" --cloud "aws"
```

---

## Análise Infrastructure-as-Code (Multi-Cloud)

### 1. Análise Terraform (Multi-Cloud)
**Arquivo**: `terraform_to_diagram.py`

**Suporta Provedores**:
- 🔷 **Azure**: `azurerm_*` → diagrams.azure.*
- 🟠 **AWS**: `aws_*` → diagrams.aws.*
- 🔵 **GCP**: `google_*` → diagrams.gcp.*
- 🖥️ **On-Premises**: `proxmox_*`, `vsphere_*` → diagrams.onprem.*

**Uso Multi-Cloud**:
```bash
# Azure
python terraform_to_diagram.py "azure_main.tf" "azure_arch" --provider azure

# AWS
python terraform_to_diagram.py "aws_main.tf" "aws_arch" --provider aws

# GCP
python terraform_to_diagram.py "gcp_main.tf" "gcp_arch" --provider gcp

# Detectar automaticamente
python terraform_to_diagram.py "main.tf" "auto_arch" --auto-detect
```

**O que faz**:
1. Lê arquivo(s) .tf
2. Detecta blocos `resource "provider_resource" "name"`
3. Mapeia para provedor correto (Azure/AWS/GCP/OnPrem)
4. Detecta relacionamentos via:
   - Atributos `depends_on`
   - Referências de recursos
   - Chaves de subnet, VPC, etc.
5. Agrupa recursos por contexto (VNet/VPC/GKE/On-Prem)
6. Gera diagrama com conexões e labels de protocolo

**Exemplo**:
```bash
# Analisou terraform-demo/main.tf com 19 recursos Azure
python terraform_to_diagram.py "terraform-demo/main.tf" "sc_demo_arch" --provider azure

# Analisou AWS infrastructure com VPCs, RDS, ALB
python terraform_to_diagram.py "aws/main.tf" "aws_multi_region" --auto-detect
```

### 2. Análise CloudFormation (AWS)
**Arquivo**: `cloudformation_to_diagram.py`

**Formato Suportado**: YAML/JSON

**Uso**:
```bash
python cloudformation_to_diagram.py "template.yaml" "aws_stack"
python cloudformation_to_diagram.py "template.json" "aws_stack"
```

**O que faz**:
1. Parse YAML/JSON CloudFormation
2. Extrai recursos da seção `Resources:`
3. Mapeia tipos CloudFormation → diagrams.aws.*
4. Detecta relacionamentos via `Ref` e `GetAtt`
5. Agrupa por Stack, camadas, VPCs
6. Gera diagrama AWS

**Exemplo**:
- Estrutura: Load Balancer → Auto Scaling Group → RDS
- Saída: `diagrams/cloudformation_stack.*`

### 3. Análise Pulumi (Multi-Cloud)
**Arquivo**: `pulumi_to_diagram.py`

**Linguagens Suportadas**: Python, Go, TypeScript, C#

**Uso**:
```bash
python pulumi_to_diagram.py "Pulumi.yaml" --language python
python pulumi_to_diagram.py "main.py" --provider azure
```

### 4. Análise Bicep (Azure)
**Arquivo**: `bicep_lab01_diagram.py`

**Desafios**:
- Bicep usa referências de módulo
- Requer inspeção manual dos parâmetros
- Melhor: Criar geradores específicos por cenário

### 5. Análise Modelo ARM (Azure)
**Arquivo**: `arm_iis_sql_diagram.py`

**Mapeamento ARM → Diagrams**:
```python
mappings = {
    "Microsoft.Compute/virtualMachines": "diagrams.azure.compute.VM",
    "Microsoft.Network/loadBalancers": "diagrams.azure.network.LoadBalancers",
    "Microsoft.Network/virtualNetworks": "diagrams.azure.network.VirtualNetworks",
    "Microsoft.Sql/servers/databases": "diagrams.azure.database.SQLDatabases",
    "Microsoft.Storage/storageAccounts": "diagrams.azure.storage.StorageAccounts",
}
```

---

## Análise de Repositório Git

### Git Repository Analysis
**Arquivo**: `git_repo_to_diagram.py`

**Detecção Automática**:
1. Clone repositório (ou use local)
2. Procura por padrões de IaC:
   - `*.tf` → Terraform
   - `*.bicep` → Bicep
   - `template*.json` ou `*.yml` → ARM/CloudFormation
   - `Pulumi.yaml` → Pulumi
   - `docker-compose.yml` → Docker Compose

3. Agrupa por camadas/serviços
4. Detecta provedores automaticamente
5. Gera diagrama unificado ou por serviço

**Uso**:
```bash
# Repositório remoto
python git_repo_to_diagram.py \
  --repo "https://github.com/microsoft/azure-quickstart-templates.git" \
  --path "demos/" \
  --output "diagrams/quickstart_arch"

# Repositório local
python git_repo_to_diagram.py \
  --local-repo "/path/to/infrastructure" \
  --auto-detect \
  --output "diagrams/local_arch"

# Raiz do repositório
python git_repo_to_diagram.py \
  --repo "." \
  --recursive \
  --group-by "service"
```

**Recursos Detectados Automaticamente**:
```
repository/
├── terraform/
│   ├── azure/
│   │   └── main.tf          → Detecta Azure
│   ├── aws/
│   │   └── main.tf          → Detecta AWS
│   └── gcp/
│       └── main.tf          → Detecta GCP
├── kubernetes/
│   ├── deployment.yaml      → K8s
│   └── service.yaml
├── docker/
│   └── docker-compose.yml   → Docker
└── docs/
    └── architecture.md      → Analisa descrição
```

---

## Análise de Texto Natural e Descrições

### Text-to-Diagram
**Arquivo**: `text_to_diagram.py` / `description_to_diagram.py`

**Formato de Entrada**: Descrição em texto natural, ASCII art, ou especificação estruturada

**Exemplos de Entrada**:

#### Exemplo 1: Descrição Natural
```
"Web servers behind load balancer, connected to database cluster on AWS,
with monitoring via CloudWatch and backups to S3"
```

#### Exemplo 2: ASCII Diagram
```
┌──────────────────┐
│  Load Balancer   │
└────────┬─────────┘
         │
    ┌────┴─────┐
    │           │
┌───▼──┐   ┌───▼──┐
│  Web1 │   │  Web2 │
└───┬──┘   └───┬──┘
    │           │
    └────┬──────┘
         │
    ┌────▼──────┐
    │ Database   │
    └────────────┘
```

#### Exemplo 3: YAML Estruturado
```yaml
architecture:
  name: "Multi-Tier App"
  provider: auto  # Detecta automaticamente
  layers:
    frontend:
      - load_balancer
      - web_servers: 3
    backend:
      - api_servers: 2
    database:
      - primary_db
      - replica_db
  connections:
    - load_balancer -> web_servers
    - web_servers -> api_servers
    - api_servers -> primary_db
    - primary_db -> replica_db
```

**Uso**:
```bash
# Descrição em texto
python text_to_diagram.py \
  --text "Web server -> Load Balancer -> Database cluster" \
  --provider aws \
  --output "diagrams/text_arch"

# Arquivo de descrição
python text_to_diagram.py \
  --file "architecture.txt" \
  --auto-detect-provider \
  --output "diagrams/text_arch"

# YAML estruturado
python text_to_diagram.py \
  --yaml "architecture.yaml" \
  --output "diagrams/yaml_arch"

# ASCII diagram
python text_to_diagram.py \
  --ascii "diagram.txt" \
  --cloud azure \
  --output "diagrams/ascii_arch"
```

**Processa**:
1. Parse natural language (NLP)
2. Detecta componentes (load balancer, database, etc.)
3. Infer relacionamentos
4. Map componentes para ícones disponíveis
5. Detecta provedor (Azure/AWS/GCP/OnPrem)
6. Gera diagrama correspondente

---

## Suporte a Múltiplos Provedores

### Ícones Disponíveis por Provedor

#### 🔷 Azure
```python
from diagrams.azure.compute import VM, AppServices, FunctionApps
from diagrams.azure.network import VirtualNetworks, LoadBalancers, ApplicationGateway
from diagrams.azure.database import SQLDatabases, CosmosDB
from diagrams.azure.storage import StorageAccounts, BlobStorage
from diagrams.azure.security import KeyVaults
from diagrams.azure.identity import ManagedIdentities
```

#### 🟠 AWS
```python
# Compute
from diagrams.aws.compute import (
    EC2, EC2Instances, ECS, EKS, Lambda, LambdaFunction,
    Fargate, Batch, ElasticBeanstalk, Lightsail,
    ElasticKubernetesService, Compute, ComputeOptimizer
)

# Network
from diagrams.aws.network import (
    VPC, ELB, ALB, NLB,
    ElbApplicationLoadBalancer, ElbNetworkLoadBalancer,
    CloudFront, Route53, APIGateway, DirectConnect,
    VpnGateway, VpnConnection, TransitGateway,
    VPCRouter, VPCElasticNetworkInterface, VPCCustomerGateway,
    VPCTrafficMirroring, PrivateSubnet, PublicSubnet,
    Endpoint, NATGateway, InternetGateway, ClientVpn
)

# Database
from diagrams.aws.database import (
    RDS, RDSInstance, RDSMysqlInstance, RDSMariadbInstance,
    Aurora, AuroraInstance, DynamoDB, ElastiCache,
    ElasticacheForRedis, ElasticacheForMemcached,
    Neptune, DocumentDB, Timestream, QLDB,
    Redshift, DatabaseMigrationService, Database,
    KeyspacesManagedApacheCassandraService
)

# Storage
from diagrams.aws.storage import (
    S3, SimpleStorageServiceS3, EBS, EFS,
    ElasticBlockStoreEBS, ElasticFileSystemEFS,
    Backup, S3Glacier, Fsx, FsxForLustre, FsxForWindowsFileServer,
    StorageGateway, Snowball, SnowballEdge, Snowmobile,
    CloudendureDisasterRecovery
)

# Security
from diagrams.aws.security import (
    IAM, IdentityAndAccessManagementIam,
    SecretsManager, KMS, KeyManagementService,
    WAF, Shield, GuardDuty, Inspector, Macie,
    SecurityHub, CertificateManager, Cognito,
    DirectoryService, FirewallManager
)

# Analytics
from diagrams.aws.analytics import (
    Athena, EMR, Kinesis, KinesisDataStreams,
    KinesisDataFirehose, KinesisDataAnalytics,
    Glue, DataPipeline, Quicksight, CloudSearch,
    Elasticsearch, ManagedStreamingForKafka
)

# Integration
from diagrams.aws.integration import (
    SQS, SNS, EventBridge, StepFunctions,
    AppSync, MQ, SimpleNotificationServiceSns,
    SimpleQueueServiceSqs
)

# Management
from diagrams.aws.management import (
    Cloudwatch, CloudwatchAlarm, CloudwatchEventTimeBased,
    Cloudtrail, Config, SystemsManager, OpsWorks,
    Organizations, ServiceCatalog, TrustedAdvisor,
    Chatbot, ManagedServices
)

# Developer Tools
from diagrams.aws.devtools import (
    Codebuild, Codecommit, Codedeploy, Codepipeline,
    Codestar, XRay, Cloud9, CommandLineInterface
)
```

#### 🔵 GCP
```python
# Compute
from diagrams.gcp.compute import (
    ComputeEngine, GCE, GKE, KubernetesEngine,
    AppEngine, GAE, Functions, GCF,
    Run, CloudRun, ContainerOptimizedOS,
    GKEOnPrem, GPU
)

# Network
from diagrams.gcp.network import (
    VPC, VirtualPrivateCloud, LoadBalancing,
    CDN, DNS, Armor, FirewallRules,
    VPN, Router, Routes, NAT,
    DedicatedInterconnect, PartnerInterconnect,
    TrafficDirector, ExternalIpAddresses,
    PremiumNetworkTier, StandardNetworkTier, Network
)

# Database
from diagrams.gcp.database import (
    SQL, CloudSQL, Spanner, Firestore,
    Bigtable, BigTable, Datastore, Memorystore
)

# Storage
from diagrams.gcp.storage import (
    GCS, Storage, Filestore, PersistentDisk
)

# Analytics
from diagrams.gcp.analytics import (
    BigQuery, Bigquery, PubSub, Pubsub,
    Dataflow, Dataproc, Datalab, Dataprep,
    DataFusion, DataCatalog, Composer, Genomics
)

# Security
from diagrams.gcp.security import (
    IAM, KMS, KeyManagementService,
    SecurityCommandCenter, ResourceManager,
    SecurityScanner, Iam
)

# API
from diagrams.gcp.api import (
    APIGateway, Endpoints, Apigee
)

# Operations (Management/Monitoring)
from diagrams.gcp.operations import (
    Monitoring, Logging, Trace, Debugger,
    Profiler, ErrorReporting
)

# ML/AI
from diagrams.gcp.ml import (
    AI, AutoML, NaturalLanguageAPI, TranslationAPI,
    VisionAPI, VideoIntelligenceAPI, SpeechToText,
    TextToSpeech, DialogFlowEnterpriseEdition,
    InferenceAPI, Jobs, TPU, AdvancedSolutionsLab
)

# IoT
from diagrams.gcp.iot import IotCore

# Migration
from diagrams.gcp.migration import TransferAppliance
```

#### 🖥️ On-Premises
```python
# Compute
from diagrams.onprem.compute import Server, Nomad

# Database
from diagrams.onprem.database import (
    PostgreSQL, MySQL, MongoDB, Oracle, Cassandra,
    Neo4J, Couchbase, Duckdb, MariaDB, Cockroachdb
)

# Network
from diagrams.onprem.network import (
    Internet, Nginx, Apache, HAProxy, Traefik,
    Kong, Caddy, Pfsense, Opnsense, Vyos,
    Tomcat, Wildfly, Pomerium, Istio, Consul
)

# Queue/Messaging
from diagrams.onprem.queue import RabbitMQ, Kafka, ActiveMQ, Celery, Nats, Zeromq

# In-Memory/Cache
from diagrams.onprem.inmemory import Redis, Memcached, Aerospike, Hazelcast

# Container/Orchestration
from diagrams.onprem.container import Docker, Containerd, Crio, Lxc, Rkt

# Kubernetes
from diagrams.onprem.vcs import Github, Gitlab, Gitea

# Monitoring
from diagrams.onprem.monitoring import (
    Prometheus, Grafana, Datadog, Splunk, Dynatrace,
    Newrelic, Thanos, Cortex, Zabbix, Sensu
)

# Logging/Aggregation
from diagrams.onprem.aggregator import Fluentd, Vector

# Analytics
from diagrams.onprem.analytics import (
    Spark, Hadoop, Flink, Beam, Hive, Presto, Trino,
    Databricks, Superset, Tableau, Metabase, Dbt
)

# ETL
from diagrams.onprem.etl import Embulk

# CI/CD
from diagrams.onprem.ci import Jenkins, Circleci, Concourseci, Droneci, GithubActions, Gitlab, Teamcity, Travis, Zuul, Bamboo
from diagrams.onprem.cd import Spinnaker, Tekton, TektonCli

# DNS
from diagrams.onprem.dns import Coredns, Powerdns

# Auth
from diagrams.onprem.auth import Boundary, BuzzfeedSso, Oauth2Proxy

# Certificates
from diagrams.onprem.certificates import CertManager, LetsEncrypt

# Client
from diagrams.onprem.client import Users, Client
```

### Detecção Automática de Provedor

O sistema detecta baseado em:

1. **Prefixos de Recurso** (IaC)
   - `azurerm_` → Azure
   - `aws_` → AWS
   - `google_` → GCP

2. **Tipo de Arquivo**
   - `template.json` → ARM (Azure)
   - `*-template.yaml` → CloudFormation (AWS)
   - `Pulumi.yaml` → Multi-cloud (Pulumi)

3. **Palavras-chave** (Texto)
   - "S3", "EC2", "RDS", "Lambda" → AWS
   - "App Service", "Functions", "CosmosDB" → Azure
   - "GKE", "Cloud Run", "BigQuery" → GCP

4. **Configuração Explícita**
   - `--provider azure|aws|gcp|onprem|hybrid`

---

## Diagrama Híbrido (Multi-Cloud + On-Premises)

### Cenário: Híbrido Azure + AWS + On-Prem

```python
with Diagram("Hybrid Multi-Cloud Architecture"):
    # On-Premises
    with Cluster("On-Premises Datacenter"):
        on_prem_db = diagrams.onprem.database.PostgreSQL("Prod DB")
        on_prem_app = diagrams.onprem.compute.Server("App Server")
    
    # Azure Cloud
    with Cluster("Azure Cloud"):
        azure_app = diagrams.azure.compute.VM("Web Server")
        azure_storage = diagrams.azure.storage.StorageAccounts("Backup")
    
    # AWS Cloud
    with Cluster("AWS Cloud"):
        aws_db = diagrams.aws.database.RDS("Failover DB")
        aws_cache = diagrams.aws.database.ElastiCache("Cache")
    
    # Conexões entre clouds
    on_prem_app >> Edge(label="VPN") >> azure_app
    on_prem_db >> Edge(label="Replication") >> aws_db
    azure_app >> azure_storage
    aws_cache >> aws_db
```

**Uso**:
```bash
python generate_diagram.py \
  --hybrid \
  --components "onprem,azure,aws" \
  --output "diagrams/hybrid_arch"
```

---

## Codificação por Cores para Camadas

Use cores de fundo diferentes para distinguir camadas arquitetônicas:

```python
# Camada Frontend
frontend_cluster_attr = {
    "fontsize": "13",
    "bgcolor": "#E3F2FD",  # Azul Claro
    "style": "rounded",
    "margin": "15"
}

# Camada Banco de Dados
database_cluster_attr = {
    "fontsize": "13",
    "bgcolor": "#FFF3E0",  # Laranja Claro
    "style": "rounded",
    "margin": "15"
}

# Balanceador de Carga
lb_cluster_attr = {
    "fontsize": "13",
    "bgcolor": "#F3E5F5",  # Roxo Claro
    "style": "rounded",
    "margin": "15"
}

# Conjunto de Disponibilidade
avset_cluster_attr = {
    "fontsize": "13",
    "bgcolor": "#E8F5E9",  # Verde Claro
    "style": "rounded",
    "margin": "15"
}
```

Aplicar a clusters:
```python
with Cluster("Frontend Subnet", graph_attr=frontend_cluster_attr):
    # componentes
```

---

## Importações Comuns de Ícones Azure

```python
from diagrams import Diagram, Cluster, Edge

# Compute
from diagrams.azure.compute import VM, AvailabilitySets, AppServices, FunctionApps, ContainerInstances

# Network
from diagrams.azure.network import (
    VirtualNetworks, Subnets,
    ApplicationGateway, FrontDoors,
    Firewall, NetworkSecurityGroupsClassic,
    RouteTables, PrivateEndpoint,
    LoadBalancers, PublicIpAddresses, NetworkInterfaces, DNSPrivateZones
)

# Database
from diagrams.azure.database import SQLServers, SQLDatabases

# Storage
from diagrams.azure.storage import StorageAccounts, BlobStorage

# Security
from diagrams.azure.security import KeyVaults

# Identity
from diagrams.azure.identity import ManagedIdentities

# Integration
from diagrams.azure.integration import ServiceBus

# Monitoring
from diagrams.azure.analytics import LogAnalyticsWorkspaces
from diagrams.azure.devops import ApplicationInsights
```

**Importante**: Sempre verifique os nomes de classe disponíveis usando:
```python
from diagrams.azure import network
print([x for x in dir(network) if not x.startswith('_')])
```

---

## Resolução de Problemas

### Dev Container Não Inicia
**Erro**: Falha ao construir a imagem Docker

**Soluções**:
1. Certifique-se de que Docker Desktop está em execução
2. Limpe e reconstrua:
   - Clique em "Dev Containers: Rebuild Container" na Palette de Comandos
   - Ou execute: `Dev Containers: Remove and Reinstall`

### GraphViz Comando Não Encontrado
**Erro**: `ExecutableNotFound: failed to execute 'dot'`

**Solução**: Este erro não deve ocorrer no dev container. Se ocorrer:
1. Verifique se o container foi construído corretamente
2. Reconstrua o container (ver acima)
3. Confirme que está executando código DENTRO do container (verifique o indicador no canto inferior esquerdo do VS Code)

### Erros de Importação Python
**Erro**: `ModuleNotFoundError: No module named 'diagrams'`

**Soluções**:
1. Confirme que está dentro do container (indicador no canto inferior esquerdo)
2. Verifique se o `postCreateCommand` executou: `pip install -e .`
3. Reinstale manualmente: `pip install -e .`

### Erros de Ícone Azure
**Erro**: `cannot import name 'PublicIPAddresses'`

**Solução**: Verifique o nome de classe exato (sensível à maiúsculas):
- Correto: `PublicIpAddresses`
- Incorreto: `PublicIPAddresses`

Listar ícones disponíveis:
```python
from diagrams.azure import network
print([x for x in dir(network) if not x.startswith('_')])
```

### Conversão DOT→Draw.io gera .xml
**Sintoma**: O conversor `graphviz2drawio` gera `<nome>.xml` em vez de `<nome>.drawio`.

**Soluções**:
1. Renomeie manualmente: `mv diagrams/<nome>.xml diagrams/<nome>.drawio`
2. Reexecute o conversor a partir do diretório do `.dot`:
   ```bash
   (cd diagrams && graphviz2drawio <nome>.dot -o <nome>.drawio)
   ```
3. Em scripts automatizados, implemente um fallback: se `<nome>.drawio` não for criado, procure por `<nome>.xml` e renomeie.

### Layout Desordenado
**Problema**: Diagramas gerados automaticamente têm layouts confusos

**Soluções**:
1. Ajuste atributos de gráfico (`nodesep`, `ranksep`)
2. Use `direction="TB"` (Top-to-Bottom) ou `"LR"` (Left-to-Right)
3. Simplifique aninhamento de cluster
4. **Melhor abordagem**: Gere automaticamente, depois refine manualmente em draw.io

---

## Arquivos de Saída

Cada geração de diagrama produz 3 arquivos:

1. **PNG** - Imagem estática para documentação/apresentações
2. **DOT** - Código-fonte GraphViz (formato texto, pode ser versionado)
3. **DRAWIO** - Diagrama editável para refinamento manual

**Localização**: Todos os arquivos vão para a subpasta `diagrams/`

**Tamanhos típicos**:
- PNG: ~100-200 KB
- DOT: ~10-15 KB
- DRAWIO: ~120-300 KB

---

## Exemplos de Diagramas Criados

### 1. Arquitetura Contoso (Manual)
- **Arquivo**: `scripts/contoso_architecture.py`
- **Componentes**: VNet, 3 subnets, Front Door, App Gateway, Web App, Function App, Service Bus, SQL, Storage, Key Vault
- **Saída**: `diagrams/contoso_architecture.*`
- **Execução**: `python scripts/contoso_architecture.py`
- **Provider**: Azure

### 2. Demo Terraform (Auto-analisado, Multi-Cloud)
- **Origem**: Arquivo Terraform com recursos Azure
- **Recursos**: 19 recursos Azure
- **Arquivo**: `scripts/terraform_to_diagram.py`
- **Saída**: `diagrams/sc_demo_arch.*`
- **Execução**: `python scripts/terraform_to_diagram.py "terraform-demo/main.tf" "sc_demo_arch" --auto-detect`
- **Provider**: Detectado automaticamente (Azure)

### 3. Bicep Lab01 (Bicep-analisado)
- **Origem**: `avm-bicep-labs/labs/lab01/`
- **Cenário**: CMK com Identidade Atribuída do Usuário
- **Arquivo**: `scripts/bicep_lab01_diagram.py`
- **Saída**: `diagrams/lab01_architecture.*`
- **Execução**: `python scripts/bicep_lab01_diagram.py`
- **Provider**: Azure

### 4. IIS + SQL 3 Camadas (ARM-analisado)
- **Origem**: `azure-quickstart-templates/demos/iis-2vm-sql-1vm/azuredeploy.json`
- **Arquitetura**: Balanceador de Carga → 2 VMs IIS → Servidor SQL
- **Arquivo**: `scripts/arm_iis_sql_diagram.py`
- **Saída**: `diagrams/iis_sql_3tier_arch.*`
- **Execução**: `python scripts/arm_iis_sql_diagram.py`
- **Provider**: Azure

### 5. Repositório Git Multi-Cloud
- **Origem**: Repositório Git com múltiplos fornecedores
- **Estrutura**: 
  ```
  infrastructure/
  ├── terraform/azure/main.tf → 10 recursos Azure
  ├── terraform/aws/main.tf → 8 recursos AWS
  ├── terraform/gcp/main.tf → 6 recursos GCP
  ```
- **Arquivo**: `scripts/git_repo_to_diagram.py`
- **Saída**: 
  - `diagrams/azure_architecture.*`
  - `diagrams/aws_architecture.*`
  - `diagrams/gcp_architecture.*`
- **Execução**: 
  ```bash
  python scripts/git_repo_to_diagram.py \
    --repo "https://github.com/user/infra-repo.git" \
    --recursive \
    --group-by "provider"
  ```
- **Provider**: Detectado por pasta/arquivo

### 6. CloudFormation AWS (Análise Automática)
- **Origem**: Template CloudFormation (YAML/JSON)
- **Componentes**: ALB, ASG, RDS, S3, CloudWatch
- **Arquivo**: `scripts/cloudformation_to_diagram.py`
- **Saída**: `diagrams/cloudformation_stack.*`
- **Execução**: 
  ```bash
  python scripts/cloudformation_to_diagram.py "template.yaml" "aws_stack"
  ```
- **Provider**: AWS

### 7. Descrição em Texto Natural
- **Origem**: Descrição em linguagem natural ou YAML
- **Entrada**: 
  ```
  "Web tier with 3 servers behind ALB, 
   connected to RDS multi-AZ cluster, 
   with caching layer using ElastiCache"
  ```
- **Arquivo**: `scripts/text_to_diagram.py`
- **Saída**: `diagrams/text_generated.*`
- **Execução**: 
  ```bash
  python scripts/text_to_diagram.py \
    --text "descrição aqui" \
    --provider aws \
    --output "diagrams/my_arch"
  ```
- **Provider**: AWS (ou detectado do texto)

### 8. Arquitetura Híbrida (On-Premises + Multi-Cloud)
- **Origem**: Arquivo de configuração híbrido
- **Cenário**: 
  - On-Premises: PostgreSQL, app servers
  - Azure: Web servers, backup storage
  - AWS: Failover database, cache
  - GCP: Analytics pipeline
- **Arquivo**: `scripts/hybrid_architecture.py`
- **Saída**: `diagrams/hybrid_architecture.*`
- **Execução**: 
  ```bash
  python scripts/hybrid_architecture.py \
    --components "onprem,azure,aws,gcp" \
    --connections "vpn,replication,cdn"
  ```
- **Provider**: Híbrido (múltiplos)

---

## Princípios Principais

1. **Gere automaticamente primeiro, refine depois**: Use scripts Python para obter 95% do diagrama, depois polir manualmente em draw.io
2. **Controle de versão de arquivos DOT**: São baseados em texto e mostram mudanças claramente
3. **Codifique por cores as camadas**: Facilita a compreensão dos diagramas à primeira vista
4. **Use clusters generosamente**: Agrupe recursos relacionados (VNets, Subnets, Grupos de Recursos)
5. **Rótulos de borda**: Rotule conexões com protocolos/portas para clareza
6. **Dev Container simplifica tudo**: GraphViz, Python e todas as dependências pré-configuradas

---

## Guia de Início Rápido

### Primeiros Passos
1. Abra o projeto no VS Code
2. Reabra em container (clique no popup ou `Ctrl+Shift+P` → "Dev Containers: Reopen in Container")
3. Aguarde o build (primeira vez: ~3-5 minutos)
4. Terminal integrado está pronto dentro do container

### Executar um Script de Diagrama
```bash
# Exemplo: executar script da arquitetura Contoso
python scripts/contoso_architecture.py

# Verificar saída
ls -la diagrams/
```

### Editar Diagrama no Draw.io
1. Navegue para `diagrams/contoso_architecture.drawio`
2. Clique no ficheiro no VS Code Explorer
3. Abre-se automaticamente no Draw.io (extensão `hediet.vscode-drawio`)
4. Edite e salve normalmente

### Analisar Infrastructure-as-Code
```bash
# Terraform
python scripts/terraform_to_diagram.py "path/to/main.tf" "project_name"

# Modelo ARM
python scripts/arm_iis_sql_diagram.py

# Bicep
python scripts/bicep_lab01_diagram.py
```

### Adicionar Novas Dependências
Modifique `pyproject.toml` e execute dentro do container:
```bash
pip install -e .
```

---

## Ambiente Dev Container vs Local

| Aspecto | Dev Container | Local (Anterior) |
|--------|---|---|
| **Setup** | Automático (Docker) | Manual (venv, GraphViz, PATH) |
| **GraphViz** | Pré-instalado | Requer instalação separada |
| **Python PATH** | Configurado automaticamente | Requer `$env:PATH` |
| **Extensões VS Code** | Instaladas automaticamente | Instalação manual |
| **Consistência** | 100% consistente entre máquinas | Pode variar por SO/versão |
| **Limpeza** | Destrua o container | Limpe venv e arquivos |
| **Performance** | Excelente em Windows com WSL2 | Nativo, mas setup complexo |