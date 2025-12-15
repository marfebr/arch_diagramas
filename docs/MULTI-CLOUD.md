# 🌐 Guia Multi-Cloud e Híbrido

Suporte para arquiteturas com **múltiplos provedores de cloud** (Azure, AWS, GCP) e **On-Premises**.

---

## 📋 Índice

1. [Detecção Automática de Provedor](#detecção-automática-de-provedor)
2. [Fluxos de Entrada](#fluxos-de-entrada)
3. [Análise Terraform Multi-Cloud](#análise-terraform-multi-cloud)
4. [Análise de Repositório Git](#análise-de-repositório-git)
5. [Análise de Texto Natural](#análise-de-texto-natural)
6. [Arquitetura Híbrida](#arquitetura-híbrida)
7. [Mapeamento de Ícones](#mapeamento-de-ícones)
8. [Exemplos Práticos](#exemplos-práticos)

---

## 🔍 Detecção Automática de Provedor

O sistema detecta automaticamente qual provedor usar baseado em:

### 1. Prefixo de Recurso (Infrastructure-as-Code)
```
azurerm_*           → Azure
aws_*               → AWS
google_*            → GCP
proxmox_*           → On-Premises (Proxmox)
vsphere_*           → On-Premises (VMware)
libvirt_*           → On-Premises (KVM/Libvirt)
```

### 2. Tipo de Arquivo
```
*.bicep             → Azure Bicep
template*.json      → Azure ARM
*-template.yaml     → AWS CloudFormation
*-template.json     → AWS CloudFormation
Pulumi.yaml         → Multi-cloud (Pulumi)
docker-compose.yml  → On-Premises/Containers
k8s*.yaml           → Kubernetes (multi-cloud)
```

### 3. Palavras-Chave (Texto/Descrição)
```
AWS:             S3, EC2, RDS, Lambda, SQS, SNS, VPC, ELB, ALB
Azure:           App Service, Functions, CosmosDB, Storage, VNet, App Gateway
GCP:             Compute Engine, GKE, Cloud SQL, BigQuery, Cloud Storage
On-Premises:     Kubernetes, Docker, PostgreSQL, MySQL, RabbitMQ, Kafka
```

### 4. Configuração Explícita
```bash
--provider azure|aws|gcp|onprem|hybrid
--cloud azure|aws|gcp
--infrastructure-type terraform|cloudformation|bicep|arm|pulumi
```

---

## 📥 Fluxos de Entrada

### Opção 1: Arquivo Local
```bash
python generate_diagram.py --file "infrastructure/main.tf"
python generate_diagram.py --file "template.yaml" --provider aws
python generate_diagram.py --file "architecture.yaml"  # Auto-detect
```

### Opção 2: Repositório Git
```bash
# Clone e analisa repositório remoto
python generate_diagram.py \
  --repo "https://github.com/user/infrastructure.git" \
  --recursive

# Usa repositório local
python generate_diagram.py \
  --repo "." \
  --path "terraform/" \
  --group-by "provider"
```

### Opção 3: Descrição em Texto
```bash
# Texto simples
python generate_diagram.py \
  --text "web servers behind load balancer connected to database" \
  --cloud aws

# Arquivo de descrição
python generate_diagram.py \
  --file "architecture.txt"

# YAML estruturado
python generate_diagram.py \
  --yaml "architecture.yaml"
```

### Opção 4: Pasta com Múltiplos Arquivos
```bash
python generate_diagram.py \
  --folder "infrastructure/" \
  --recursive \
  --cloud auto  # Detecta cada arquivo

# Agrupa por provider
python generate_diagram.py \
  --folder "terraform/" \
  --group-by "provider"

# Agrupa por camada
python generate_diagram.py \
  --folder "infrastructure/" \
  --group-by "layer"
```

---

## ⚙️ Análise Terraform Multi-Cloud

### Suporte de Provedores

```python
# Mapeamento automático de providers

PROVIDER_MAPPING = {
    # Azure
    'azurerm_resource_group': 'azure.compute.ResourceGroups',
    'azurerm_virtual_network': 'azure.network.VirtualNetworks',
    'azurerm_subnet': 'azure.network.Subnets',
    'azurerm_linux_virtual_machine': 'azure.compute.VM',
    'azurerm_sql_server': 'azure.database.SQLServers',
    'azurerm_storage_account': 'azure.storage.StorageAccounts',
    
    # AWS
    'aws_vpc': 'aws.network.VPC',
    'aws_subnet': 'aws.network.Subnet',
    'aws_instance': 'aws.compute.EC2',
    'aws_rds_cluster': 'aws.database.RDS',
    'aws_s3_bucket': 'aws.storage.S3',
    'aws_lb': 'aws.network.ALB',
    'aws_sqs_queue': 'aws.integration.SQS',
    
    # GCP
    'google_compute_network': 'gcp.network.VPC',
    'google_compute_subnetwork': 'gcp.network.Subnet',
    'google_compute_instance': 'gcp.compute.ComputeEngine',
    'google_sql_database_instance': 'gcp.database.CloudSQL',
    'google_storage_bucket': 'gcp.storage.GCS',
    'google_container_cluster': 'gcp.compute.GKE',
    
    # On-Premises
    'proxmox_vm_qemu': 'onprem.compute.Server',
    'vsphere_virtual_machine': 'onprem.compute.Server',
    'docker_container': 'onprem.container.Docker',
    'kubernetes_pod': 'onprem.container.Kubernetes',
}
```

### Exemplo: Terraform Multi-Cloud

**Ficheiro**: `infrastructure/main.tf`
```hcl
# Azure Resources
resource "azurerm_resource_group" "rg" {
  name     = "prod-rg"
  location = "West Europe"
}

resource "azurerm_virtual_network" "vnet" {
  name                = "prod-vnet"
  resource_group_name = azurerm_resource_group.rg.name
}

# AWS Resources
resource "aws_vpc" "main" {
  cidr_block = "10.0.0.0/16"
}

resource "aws_rds_cluster" "main" {
  cluster_identifier = "prod-cluster"
  engine             = "aurora-mysql"
}

# Conexão híbrida (VPN/Expressroute)
resource "azurerm_virtual_network_peering" "to_aws" {
  # Configuração de peering/VPN
}
```

**Execução**:
```bash
python terraform_to_diagram.py "main.tf" "hybrid_arch" --auto-detect

# Saída:
# diagrams/hybrid_arch.png        - Imagem completa
# diagrams/hybrid_arch.dot        - Gráfico em DOT
# diagrams/hybrid_arch.drawio     - Editável em Draw.io
# diagrams/azure_segment.dot      - Apenas Azure
# diagrams/aws_segment.dot        - Apenas AWS
```

---

## 🔄 Análise de Repositório Git

### Detecção Automática por Pasta

```
my-infrastructure/
├── terraform/
│   ├── azure/
│   │   ├── main.tf              → 10 recursos Azure
│   │   ├── network.tf
│   │   └── variables.tf
│   ├── aws/
│   │   ├── main.tf              → 8 recursos AWS
│   │   └── database.tf
│   └── gcp/
│       ├── main.tf              → 6 recursos GCP
│       └── kubernetes.tf
├── kubernetes/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── docker/
│   └── docker-compose.yml
└── docs/
    └── architecture.md
```

### Execução com Git

```bash
# Repositório remoto - Clone automático
python git_repo_to_diagram.py \
  --repo "https://github.com/microsoft/azure-quickstart-templates.git" \
  --path "demos/" \
  --output "diagrams/quickstart"

# Repositório local
python git_repo_to_diagram.py \
  --local-repo "/path/to/infrastructure" \
  --recursive

# Agrupar por provedor
python git_repo_to_diagram.py \
  --repo "." \
  --recursive \
  --group-by "provider" \
  --output-per-group

# Agrupar por serviço/layer
python git_repo_to_diagram.py \
  --repo "." \
  --recursive \
  --group-by "layer" \
  --output-per-group
```

### Saída Multi-Provedor

```
diagrams/
├── github_azure_kubernetes_deployment.dot
├── github_aws_rds_cluster.dot
├── github_gcp_app_engine.dot
├── github_onprem_docker_services.dot
├── combined_architecture.dot          # Todos juntos
└── provider_summary.txt               # Resumo
```

---

## 💬 Análise de Texto Natural

### Formato 1: Descrição Simples

```bash
python text_to_diagram.py \
  --text "Three web servers behind a load balancer, 
           connected to a database cluster with 
           read replicas, backed by S3 storage" \
  --cloud aws \
  --output "diagrams/text_architecture"
```

### Formato 2: YAML Estruturado

**Ficheiro**: `architecture.yaml`
```yaml
diagram:
  name: "Enterprise Application"
  provider: hybrid  # ou auto-detect
  
  components:
    frontend:
      - load_balancer: "ALB"
      - web_servers: 
          count: 3
          provider: aws
          
    backend:
      - api_servers:
          count: 2
          provider: aws
      - cache:
          type: "ElastiCache"
          provider: aws
          
    database:
      - primary:
          type: "RDS"
          engine: "PostgreSQL"
          provider: aws
      - replica:
          type: "CloudSQL"
          provider: gcp
          
    on_premises:
      - file_server:
          provider: onprem
      - legacy_app:
          provider: onprem
  
  connections:
    - frontend -> backend:
        label: "HTTPS 443"
        color: green
    - backend -> database:
        label: "SQL 5432"
        color: blue
    - database:replica -> on_premises:file_server:
        type: "replication"
        label: "VPN Tunnel"
        color: red
```

**Execução**:
```bash
python text_to_diagram.py \
  --yaml "architecture.yaml" \
  --output "diagrams/enterprise_app"
```

### Formato 3: ASCII Diagram

**Ficheiro**: `diagram.txt`
```
┌─────────────────┐
│  Internet Users │
└────────┬────────┘
         │ HTTPS/80
    ┌────▼────────┐
    │ Load        │
    │ Balancer    │
    │ (AWS ALB)   │
    └────┬────────┘
         │
    ┌────┴──────────┐
    │               │
┌───▼──┐      ┌────▼──┐
│  Web │      │  Web  │
│  1   │      │  2    │
└───┬──┘      └───┬───┘
    │             │
    └─────┬───────┘
          │ MySQL
      ┌───▼────────┐
      │ Database   │
      │ (RDS)      │
      └────────────┘
```

**Execução**:
```bash
python text_to_diagram.py \
  --ascii "diagram.txt" \
  --cloud aws \
  --output "diagrams/from_ascii"
```

---

## 🏗️ Arquitetura Híbrida

### Definição

Combina **múltiplos provedores de cloud** com **On-Premises**:

```python
HYBRID_EXAMPLE = {
    "azure": {
        "name": "Azure East",
        "resources": ["web_servers", "storage"]
    },
    "aws": {
        "name": "AWS US-East",
        "resources": ["database", "cache"]
    },
    "gcp": {
        "name": "GCP Europe",
        "resources": ["analytics", "ml_pipeline"]
    },
    "onprem": {
        "name": "On-Premises DC",
        "resources": ["legacy_app", "file_server"]
    },
    "connections": [
        {
            "from": "azure:web_servers",
            "to": "aws:database",
            "type": "https",
            "label": "ExpressRoute + VPN"
        }
    ]
}
```

### Exemplo Prático: Banco Global

```bash
python hybrid_architecture.py \
  --components "azure,aws,gcp,onprem" \
  --template "global_banking_infrastructure" \
  --output "diagrams/global_bank"
```

**Resultado**:
```
┌─────────────────────────────────────────────────────────┐
│                 Global Banking Infra                    │
├──────────────┬──────────────┬──────────────┬────────────┤
│    Azure     │     AWS      │     GCP      │ On-Prem    │
│  East        │  US-East     │  Europe      │  DC        │
├──────────────┼──────────────┼──────────────┼────────────┤
│ • Web Tier   │ • RDS Master │ • BigQuery   │ • Legacy   │
│ • App Svc    │ • ElastiCache│ • Cloud ML   │ • DB       │
│ • Backup     │ • Lambda     │ • Pub/Sub    │ • NFS      │
└──────────────┴──────────────┴──────────────┴────────────┘
     ↓              ↓                ↓            ↓
   (VPN) ────────────────────────────────────────
```

---

## 🗺️ Mapeamento de Ícones

### Azure → Diagrams
```python
AZURE_MAPPING = {
    'virtualMachines': 'diagrams.azure.compute.VM',
    'appServices': 'diagrams.azure.compute.AppServices',
    'functionApps': 'diagrams.azure.compute.FunctionApps',
    'virtualNetworks': 'diagrams.azure.network.VirtualNetworks',
    'loadBalancers': 'diagrams.azure.network.LoadBalancers',
    'sqlDatabases': 'diagrams.azure.database.SQLDatabases',
    'storageAccounts': 'diagrams.azure.storage.StorageAccounts',
    'cosmosDB': 'diagrams.azure.database.CosmosDB',
    'keyVaults': 'diagrams.azure.security.KeyVaults',
}
```

### AWS → Diagrams
```python
AWS_MAPPING = {
    'instance': 'diagrams.aws.compute.EC2',
    'lambda': 'diagrams.aws.compute.Lambda',
    'ecs': 'diagrams.aws.compute.ECS',
    'vpc': 'diagrams.aws.network.VPC',
    'elb': 'diagrams.aws.network.ELB',
    'rds': 'diagrams.aws.database.RDS',
    's3': 'diagrams.aws.storage.S3',
    'sqs': 'diagrams.aws.integration.SQS',
}
```

### GCP → Diagrams
```python
GCP_MAPPING = {
    'compute_engine': 'diagrams.gcp.compute.ComputeEngine',
    'gke': 'diagrams.gcp.compute.GKE',
    'cloud_sql': 'diagrams.gcp.database.CloudSQL',
    'bigquery': 'diagrams.gcp.analytics.BigQuery',
    'gcs': 'diagrams.gcp.storage.GCS',
}
```

### On-Premises → Diagrams
```python
ONPREM_MAPPING = {
    'kubernetes': 'diagrams.onprem.container.Kubernetes',
    'docker': 'diagrams.onprem.container.Docker',
    'postgresql': 'diagrams.onprem.database.PostgreSQL',
    'mysql': 'diagrams.onprem.database.MySQL',
    'rabbitmq': 'diagrams.onprem.queue.RabbitMQ',
    'kafka': 'diagrams.onprem.queue.Kafka',
}
```

---

## 💡 Exemplos Práticos

### Exemplo 1: Análise Terraform com Auto-Detect

```bash
# Arquivo mix Azure + AWS
python terraform_to_diagram.py \
  --file "mixed_cloud.tf" \
  --auto-detect \
  --output "diagrams/mixed_arch"

# Resultado: Detecta e separa
# diagrams/mixed_arch_azure.dot
# diagrams/mixed_arch_aws.dot
# diagrams/mixed_arch_combined.dot
```

### Exemplo 2: Repositório Git Complexo

```bash
# Clona e analisa
python git_repo_to_diagram.py \
  --repo "https://github.com/cloud-templates/multi-cloud.git" \
  --recursive \
  --group-by "provider" \
  --output-per-group \
  --format "png,dot,drawio"

# Gera por cloud:
# diagrams/terraform_azure_resources.png
# diagrams/terraform_aws_resources.png
# diagrams/terraform_gcp_resources.png
# diagrams/kubernetes_deployments.png
# diagrams/docker_services.png
```

### Exemplo 3: Descrição em Texto → Diagrama AWS

```bash
python text_to_diagram.py \
  --text "
  Web tier: 3 EC2 instances behind ALB (port 80/443)
  App tier: 2 Lambda functions triggered by API Gateway
  Database: RDS Aurora MySQL with read replica
  Cache: ElastiCache Redis cluster
  Storage: S3 for media, DynamoDB for sessions
  Monitoring: CloudWatch for all components
  " \
  --cloud aws \
  --output "diagrams/aws_from_text"
```

### Exemplo 4: Arquitetura Híbrida

```bash
python hybrid_architecture.py \
  --azure "azure_config.yaml" \
  --aws "aws_config.yaml" \
  --gcp "gcp_config.yaml" \
  --onprem "onprem_config.yaml" \
  --connections "vpn,expressroute,cdn" \
  --output "diagrams/global_hybrid"
```

---

## 🔧 Configuração por Provider

### Azure
```bash
--provider azure
--auth-method "managed-identity|spn|user"
--location "westeurope|eastus|etc"
```

### AWS
```bash
--provider aws
--region "us-east-1|eu-west-1|etc"
--auth-method "iam|sso|profile"
```

### GCP
```bash
--provider gcp
--project "my-project"
--region "us-central1|europe-west1|etc"
```

### On-Premises
```bash
--provider onprem
--datacenter "dc1|dc2"
--infrastructure "kubernetes|docker|vmware|proxmox"
```

---

## 📊 Saídas Suportadas

Para qualquer entrada:
```bash
--output-formats "png,dot,drawio,svg,pdf"
--output-dir "diagrams/"
--group-by "provider|layer|service|none"
```

---

**Última atualização**: Dezembro 2025
