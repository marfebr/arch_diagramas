# 📥 Análise de Repositório Git e Texto

Guia detalhado para gerar diagramas a partir de **repositórios Git** e **descrições em texto natural**.

---

## 📖 Índice

1. [Análise de Repositório Git](#análise-de-repositório-git)
2. [Análise de Texto Natural](#análise-de-texto-natural)
3. [Detecção Automática](#detecção-automática)
4. [Exemplos Práticos](#exemplos-práticos)
5. [Troubleshooting](#troubleshooting)

---

## 🔄 Análise de Repositório Git

### O que é Detectado

```
repository/
├── Terraform files (.tf)
│   └── Recurso Provider + configuração
├── CloudFormation (template.yaml/.json)
│   └── Stack definition
├── Bicep files (.bicep)
│   └── Azure modular infrastructure
├── ARM templates (azuredeploy.json)
│   └── Azure Resource Manager
├── Pulumi files (Pulumi.yaml + main.py/.ts/.go)
│   └── Multi-cloud IaC
├── Kubernetes manifests (*.yaml)
│   └── Container orchestration
├── Docker Compose (docker-compose.yml)
│   └── Local container setup
└── Documentation (*.md)
    └── Pode conter descrições de arquitetura
```

### Uso Básico

```bash
# 1. Repositório remoto (clona automaticamente)
python git_repo_to_diagram.py \
  --repo "https://github.com/microsoft/azure-quickstart-templates.git" \
  --output "diagrams/azure_templates"

# 2. Repositório local
python git_repo_to_diagram.py \
  --local-repo "/path/to/my-infrastructure" \
  --output "diagrams/my_infra"

# 3. Pasta do projeto atual
python git_repo_to_diagram.py \
  --repo "." \
  --recursive
```

### Opções Avançadas

#### Agrupar por Provedor

```bash
python git_repo_to_diagram.py \
  --repo "." \
  --recursive \
  --group-by "provider" \
  --output-per-group

# Saída:
# diagrams/provider_azure.png
# diagrams/provider_aws.png
# diagrams/provider_gcp.png
# diagrams/provider_onprem.png
```

#### Agrupar por Camada/Serviço

```bash
python git_repo_to_diagram.py \
  --repo "." \
  --recursive \
  --group-by "layer" \
  --output-per-group

# Saída:
# diagrams/layer_frontend.png
# diagrams/layer_backend.png
# diagrams/layer_database.png
# diagrams/layer_storage.png
```

#### Filtrar por Extensão

```bash
# Apenas Terraform
python git_repo_to_diagram.py \
  --repo "." \
  --extensions "tf"

# Apenas AWS CloudFormation
python git_repo_to_diagram.py \
  --repo "." \
  --extensions "yaml,json" \
  --provider "aws"

# Kubernetes
python git_repo_to_diagram.py \
  --repo "." \
  --extensions "yaml" \
  --filter "kind: (Deployment|Service|Ingress)"
```

#### Profundidade Recursiva

```bash
# Máximo 2 níveis
python git_repo_to_diagram.py \
  --repo "." \
  --recursive \
  --max-depth 2

# Apenas nível raiz
python git_repo_to_diagram.py \
  --repo "." \
  --max-depth 0
```

### Estrutura de Detecção

#### Terraform

**Detecta**:
- Provider blocks (`terraform {}`, `provider {}`)
- Resource types e nomes
- Variables e outputs
- Modules e suas origens
- Data sources

**Exemplo**:
```hcl
# Arquivo: terraform/azure/main.tf
provider "azurerm" {
  version = "~> 3.0"
}

resource "azurerm_resource_group" "rg" {
  name     = "prod-rg"
  location = "West Europe"
}

resource "azurerm_virtual_machine" "vm" {
  name                = "web-vm-01"
  resource_group_name = azurerm_resource_group.rg.name
}

# → Detectado como: Azure provider com 2 recursos
```

#### CloudFormation (AWS)

**Detecta**:
- Resources section
- Parameters e Outputs
- Tipos de recurso AWS
- Relacionamentos via Ref/GetAtt

**Exemplo**:
```yaml
# Arquivo: cloudformation/web-stack.yaml
AWSTemplateFormatVersion: '2010-09-09'

Resources:
  WebServer:
    Type: AWS::EC2::Instance
    Properties:
      ImageId: ami-0c55b159cbfafe1f0
      InstanceType: t2.micro
  
  Database:
    Type: AWS::RDS::DBInstance
    Properties:
      DBInstanceClass: db.t3.small
      Engine: postgres

# → Detectado como: AWS provider com 2 recursos
```

#### Kubernetes

**Detecta**:
- Deployments
- Services
- Ingress
- ConfigMaps
- StatefulSets
- DaemonSets

**Exemplo**:
```yaml
# Arquivo: kubernetes/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-app
spec:
  replicas: 3
  containers:
  - name: web
    image: nginx:latest
---
apiVersion: v1
kind: Service
metadata:
  name: web-svc
spec:
  type: LoadBalancer
  ports:
  - port: 80

# → Detectado como: Kubernetes com Deployment + Service
```

### Mapeamento de Camadas

```python
LAYER_DETECTION = {
    "frontend": ["loadbalancer", "web", "cdn", "dns"],
    "backend": ["api", "app", "function", "worker"],
    "database": ["db", "database", "sql", "rds", "cosmos"],
    "storage": ["storage", "bucket", "blob", "s3"],
    "cache": ["redis", "memcached", "elasticache"],
    "message": ["queue", "topic", "bus", "kafka", "sqs"],
    "monitoring": ["logs", "metrics", "monitoring", "observability"],
    "security": ["vault", "secret", "kms", "iam"],
}
```

---

## 💬 Análise de Texto Natural

### Formato 1: Descrição Simples

```bash
# Comando inline
python text_to_diagram.py \
  --text "Web servers behind load balancer, connected to database cluster" \
  --cloud aws

# Resultado: Detecta componentes e gera diagrama
```

**O que é Detectado**:
- Componentes: "web servers", "load balancer", "database"
- Quantidade: "behind" implica múltiplas instâncias
- Relacionamentos: "connected to" = conexão
- Provider: "aws" = AWS icons

### Formato 2: YAML Estruturado

**Ficheiro**: `architecture.yaml`
```yaml
diagram:
  name: "E-commerce Platform"
  provider: aws
  
  layers:
    frontend:
      - cdn:
          type: CloudFront
          description: "Global content delivery"
      - load_balancer:
          type: ALB
          description: "Application load balancing"
          port: [80, 443]
      - web_servers:
          count: 3
          type: EC2
          instance_type: t3.medium
    
    backend:
      - api_servers:
          count: 2
          type: Lambda
          runtime: python3.9
          memory: 512
      - message_queue:
          type: SQS
          visibility_timeout: 300
      - cache:
          type: ElastiCache
          engine: redis
          node_type: cache.t3.micro
    
    database:
      - primary_db:
          type: RDS
          engine: PostgreSQL
          multi_az: true
      - analytics_db:
          type: RedShift
          description: "Data warehouse"
    
    storage:
      - media_storage:
          type: S3
          versioning: true
      - backup:
          type: S3
          lifecycle: "transition to Glacier after 30 days"
    
    security:
      - secrets:
          type: SecretsManager
          rotation: true
      - iam:
          type: IAM
          description: "Identity and access management"

  connections:
    - source: cdn
      target: load_balancer
      label: "Cache miss"
      protocol: HTTPS
    
    - source: load_balancer
      target: web_servers
      label: "Port 80/443"
      protocol: HTTP/HTTPS
    
    - source: web_servers
      target: api_servers
      label: "API calls"
    
    - source: api_servers
      target: message_queue
      label: "Async jobs"
    
    - source: api_servers
      target: cache
      label: "Session cache"
    
    - source: api_servers
      target: primary_db
      label: "Read/Write"
    
    - source: primary_db
      target: analytics_db
      label: "ETL"
      periodic: "daily at 2 AM"
    
    - source: api_servers
      target: media_storage
      label: "Upload/Download"
    
    - source: primary_db
      target: backup
      label: "Backup"
      periodic: "hourly"

  monitoring:
    - cloudwatch:
        metrics: ["CPUUtilization", "NetworkIn", "ErrorCount"]
        alarms:
          - high_cpu: "> 80%"
          - high_errors: "> 1%"
```

**Execução**:
```bash
python text_to_diagram.py \
  --yaml "architecture.yaml" \
  --output "diagrams/ecommerce_architecture"

# Gera: PNG, DOT, DRAWIO com layout automático
```

### Formato 3: Markdown com Blocos de Código

**Ficheiro**: `architecture.md`
````markdown
# Application Architecture

## Frontend
- CloudFront CDN (global)
- ALB (Application Load Balancer)
- 3x EC2 t3.medium web servers

## Backend
- 2x Lambda functions (async)
- SQS message queue
- ElastiCache Redis (sessions)

## Database
- RDS PostgreSQL (primary + replica)
- RedShift (analytics)

## Storage
- S3 (media files)
- S3 Glacier (long-term backup)

## Connections
CloudFront -> ALB -> EC2 -> Lambda -> SQS
Lambda -> RDS -> RedShift
EC2 -> ElastiCache
EC2 -> S3
RDS -> S3 (backups)
````

**Execução**:
```bash
python text_to_diagram.py \
  --markdown "architecture.md" \
  --cloud aws \
  --parse-blocks \
  --output "diagrams/from_markdown"
```

### Formato 4: ASCII Diagram

**Ficheiro**: `diagram.txt`
```
                    ┌─────────────────┐
                    │   CDN/Origin    │
                    │  (CloudFront)   │
                    └────────┬────────┘
                             │ HTTPS
                    ┌────────▼────────┐
                    │      Load       │
                    │    Balancer     │
                    │     (ALB)       │
                    └────────┬────────┘
                             │
                    ┌────────┴────────┐
                    │                 │
          ┌─────────▼──────┐  ┌──────▼─────────┐
          │  Web Server 1  │  │ Web Server 2   │
          └────────┬───────┘  └────────┬───────┘
                   │                   │
                   └─────────┬─────────┘
                             │ HTTP
                    ┌────────▼────────┐
                    │   API Gateway   │
                    └────────┬────────┘
                             │
          ┌──────────────────┼──────────────────┐
          │                  │                  │
    ┌─────▼──────┐    ┌─────▼──────┐   ┌──────▼──────┐
    │  Lambda 1  │    │  Lambda 2  │   │    Lambda   │
    │  (Compute) │    │  (Auth)    │   │  (Upload)   │
    └─────┬──────┘    └─────┬──────┘   └──────┬──────┘
          │                 │                  │
          └────────┬────────┴──────────────────┘
                   │
        ┌──────────┴──────────┐
        │                     │
  ┌─────▼──────┐       ┌─────▼──────┐
  │ RDS Primary│ ◄────► │ RDS Replica│
  │ (Write)    │ Replication (Read) │
  └─────┬──────┘       └────────────┘
        │
   ┌────▼──────┐
   │ RedShift  │
   │(Analytics)│
   └───────────┘
```

**Execução**:
```bash
python text_to_diagram.py \
  --ascii "diagram.txt" \
  --cloud aws \
  --output "diagrams/from_ascii"
```

---

## 🔍 Detecção Automática

### Detectar Provider de Texto

```python
# Palavras-chave por provedor

AWS_KEYWORDS = [
    'EC2', 'S3', 'RDS', 'Lambda', 'SQS', 'SNS',
    'ALB', 'NLB', 'VPC', 'CloudFront', 'CloudWatch',
    'ECS', 'Fargate', 'DynamoDB', 'ElastiCache'
]

AZURE_KEYWORDS = [
    'VM', 'App Service', 'Functions', 'Cosmos',
    'Storage Account', 'SQL Database', 'App Gateway',
    'VNet', 'Key Vault', 'Managed Identity'
]

GCP_KEYWORDS = [
    'Compute Engine', 'GKE', 'Cloud Run', 'Cloud SQL',
    'BigQuery', 'Cloud Storage', 'Pub/Sub', 'Cloud Load'
]

ONPREM_KEYWORDS = [
    'Docker', 'Kubernetes', 'PostgreSQL', 'MySQL',
    'RabbitMQ', 'Kafka', 'Redis', 'MongoDB'
]
```

**Exemplo**:
```bash
# Detecta automaticamente
python text_to_diagram.py \
  --text "EC2 instances with ECS, RDS database, S3 storage" \
  # → Detectado como AWS (múltiplas keywords)

python text_to_diagram.py \
  --text "Virtual Machines with App Service and Cosmos DB" \
  # → Detectado como Azure
```

### Detectar Tipo de Arquivo

```python
# Extensões e tipos

IaC_DETECTORS = {
    '.tf': ('terraform', 'auto'),
    '.bicep': ('bicep', 'azure'),
    '.yaml': [
        ('Pulumi.yaml', 'pulumi', 'auto'),
        ('docker-compose.yml', 'docker', 'onprem'),
        ('kind:', 'kubernetes', 'container'),
        ('Resources:', 'cloudformation', 'aws'),
    ],
    '.json': [
        ('$schema.*deployment', 'arm', 'azure'),
        ('AWSTemplateFormatVersion', 'cloudformation', 'aws'),
    ],
    '.md': ('markdown_doc', 'auto'),
    '.txt': ('text_description', 'auto'),
}
```

---

## 💡 Exemplos Práticos

### Exemplo 1: Repositório Azure Templates

```bash
python git_repo_to_diagram.py \
  --repo "https://github.com/Azure/azure-quickstart-templates.git" \
  --path "demos/" \
  --extensions "json" \
  --max-depth 1 \
  --output "diagrams/azure_templates"

# Analisa todos os templates ARM
# Gera diagramas separados por template
# Saída: diagrams/azure_templates_*.png
```

### Exemplo 2: Infraestrutura Multi-Cloud Local

```bash
python git_repo_to_diagram.py \
  --local-repo "infrastructure/" \
  --recursive \
  --group-by "provider" \
  --output-per-group \
  --format "png,dot,drawio"

# Estrutura:
# infrastructure/
# ├── terraform/azure/
# ├── terraform/aws/
# ├── terraform/gcp/
# └── kubernetes/

# Saída:
# diagrams/provider_azure.*
# diagrams/provider_aws.*
# diagrams/provider_gcp.*
# diagrams/kubernetes.*
```

### Exemplo 3: Texto → Diagrama Completo

```bash
cat > arch.txt << EOF
Architecture for Global E-Commerce Platform:

Frontend:
- CloudFront CDN serving static content globally
- Application Load Balancer in each region
- 3 EC2 instances per region running Node.js app

Backend:
- Lambda for authentication and microservices
- SQS for async job processing
- ElastiCache Redis for session storage
- API Gateway for REST endpoints

Data:
- RDS PostgreSQL multi-AZ for transactional data
- RedShift cluster for analytics
- S3 for media files with intelligent tiering
- DynamoDB for user preferences (NoSQL)

Monitoring:
- CloudWatch for metrics and logs
- X-Ray for distributed tracing
- SNS for alerting
EOF

python text_to_diagram.py \
  --file "arch.txt" \
  --cloud aws \
  --output "diagrams/ecommerce_from_text"
```

### Exemplo 4: Markdown Documentation → Diagram

```bash
python text_to_diagram.py \
  --markdown "docs/architecture.md" \
  --auto-detect \
  --extract-sections "architecture,infrastructure,components" \
  --output "diagrams/from_docs"
```

---

## 🔧 Opções Avançadas

### Cache de Repositórios

```bash
# Reutilizar repositório local previamente clonado
python git_repo_to_diagram.py \
  --repo "https://github.com/user/repo.git" \
  --use-cache \
  --cache-dir "/tmp/git_cache"
```

### Filtros Avançados

```bash
# Apenas recursos específicos
python git_repo_to_diagram.py \
  --repo "." \
  --resource-filter ".*database.*|.*storage.*" \
  --exclude-filter ".*test.*|.*example.*"

# Apenas recursos de produção
python git_repo_to_diagram.py \
  --repo "." \
  --environment "production" \
  --exclude-pattern "*dev*|*test*"
```

### Tagging Automático

```bash
# Adicionar tags aos recursos baseado em nomes
python text_to_diagram.py \
  --file "architecture.yaml" \
  --auto-tag \
  --tags "criticality,cost-center,owner,environment"
```

---

## 🐛 Troubleshooting

### Git Clone Falha

```bash
# Especificar branch
python git_repo_to_diagram.py \
  --repo "https://github.com/user/repo.git" \
  --branch "main"

# Com credenciais (SSH)
python git_repo_to_diagram.py \
  --repo "git@github.com:user/repo.git" \
  --ssh-key "/path/to/id_rsa"

# Com token (HTTPS)
python git_repo_to_diagram.py \
  --repo "https://github.com/user/repo.git" \
  --token "ghp_xxxxxxxxxxxxx"
```

### Arquivo Não Reconhecido

```bash
# Especificar tipo explicitamente
python git_repo_to_diagram.py \
  --repo "." \
  --file-type "terraform"

# Ou especificar provider
python git_repo_to_diagram.py \
  --repo "." \
  --provider "aws"
```

### Muitos Recursos (Timeout)

```bash
# Limitar por profundidade
python git_repo_to_diagram.py \
  --repo "." \
  --max-depth 2

# Limitar por número
python git_repo_to_diagram.py \
  --repo "." \
  --max-resources 50
```

---

**Última atualização**: Dezembro 2025
