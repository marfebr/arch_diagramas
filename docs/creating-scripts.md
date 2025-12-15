# Criar Novos Scripts de Diagrama

Guia para criar scripts Python que geram diagramas Azure.

---

## Estrutura Básica

```python
#!/usr/bin/env python3
"""
Descrição: Diagrama da arquitetura [Nome]
Recursos: Listar recursos Azure principais
Saída: diagrams/[nome_arquivo].{png,dot,drawio}
"""

import subprocess
from diagrams import Diagram, Cluster, Edge
from diagrams.azure.compute import VM
from diagrams.azure.network import VirtualNetworks
from diagrams.azure.database import SQLDatabases

# 1. Configurar atributos do gráfico
graph_attr = {
    "splines": "ortho",      # Linhas retas (ortogonais)
    "nodesep": "0.8",        # Espaçamento entre nós
    "ranksep": "1.2",        # Espaçamento entre filas
    "fontsize": "14",
    "bgcolor": "white",
    "pad": "0.5"
}

# 2. Definir cores para camadas
vnet_attr = {
    "fontsize": "13",
    "bgcolor": "#E3F2FD",    # Azul claro
    "style": "rounded",
    "margin": "15"
}

database_attr = {
    "fontsize": "13",
    "bgcolor": "#FFF3E0",    # Laranja claro
    "style": "rounded",
    "margin": "15"
}

# 3. Criar diagrama
with Diagram(
    "Minha Arquitetura Azure",
    filename="diagrams/meu_diagrama",
    show=False,
    direction="TB",  # Top-to-Bottom
    outformat=["png", "dot"],
    graph_attr=graph_attr
) as diag:
    
    # 4. Criar recursos dentro de clusters
    with Cluster("Rede Virtual", graph_attr=vnet_attr):
        vnet = VirtualNetworks("VNet-001")
        vm1 = VM("VM-Web-001")
        vm2 = VM("VM-Web-002")
    
    with Cluster("Dados", graph_attr=database_attr):
        db = SQLDatabases("SQL-DB-001")
    
    # 5. Definir conexões (arestas)
    vnet >> [vm1, vm2]
    [vm1, vm2] >> Edge(label="SQL Port 1433") >> db

# 6. Converter DOT para DRAWIO (automático)
try:
    subprocess.run([
        "graphviz2drawio",
        "diagrams/meu_diagrama.dot",
        "-o",
        "diagrams/meu_diagrama.drawio"
    ], check=True)
    print("✓ Diagrama convertido para Draw.io")
except Exception as e:
    print(f"⚠ Aviso: Não foi possível converter para Draw.io: {e}")

print("✓ Diagrama gerado: diagrams/meu_diagrama.{png,dot,drawio}")
```

---

## Padrões Comuns

### 1. Diagrama Linear Simples
```python
with Diagram("Linear Architecture"):
    web = VM("Web Server")
    db = SQLDatabases("Database")
    
    web >> db
```

### 2. Arquitetura em Camadas
```python
with Diagram("3-Tier Architecture"):
    with Cluster("Frontend"):
        web = VM("Web Server")
    
    with Cluster("Application"):
        app = VM("App Server")
    
    with Cluster("Database"):
        db = SQLDatabases("DB")
    
    web >> app >> db
```

### 3. Load Balanced
```python
from diagrams.azure.network import LoadBalancers

with Diagram("Load Balanced"):
    lb = LoadBalancers("Load Balancer")
    vms = [VM(f"Web-{i}") for i in range(1, 4)]
    
    lb >> vms
```

### 4. Com Múltiplas Conexões
```python
with Diagram("Complex"):
    web = VM("Web")
    cache = StorageAccounts("Cache")
    db = SQLDatabases("DB")
    queue = ServiceBus("Queue")
    
    web >> [cache, db, queue]
```

---

## Ícones Disponíveis

### Compute
```python
from diagrams.azure.compute import (
    VM,                    # Máquina Virtual
    AvailabilitySets,      # Availability Set
    FunctionApps,          # Function App
    ContainerInstances,    # Container Instances
    AppServices            # App Service
)
```

### Network
```python
from diagrams.azure.network import (
    VirtualNetworks,       # VNet
    Subnets,              # Subnet
    LoadBalancers,        # Load Balancer
    ApplicationGateway,   # App Gateway
    FrontDoors,           # Front Door
    NetworkSecurityGroupsClassic,  # NSG
    PublicIpAddresses,    # Public IP (nota: 'Ip' não 'IP')
    NetworkInterfaces,    # NIC
    PrivateEndpoint,      # Private Endpoint
    DNSPrivateZones       # Private DNS Zone
)
```

### Database
```python
from diagrams.azure.database import (
    SQLServers,           # SQL Server
    SQLDatabases,         # SQL Database
    CosmosDB,             # Cosmos DB
    MySQL,                # MySQL
    PostgreSQL            # PostgreSQL
)
```

### Storage
```python
from diagrams.azure.storage import (
    StorageAccounts,      # Storage Account
    BlobStorage,          # Blob Storage
    FileShares,           # File Shares
    Disks                 # Managed Disks
)
```

### Security & Identity
```python
from diagrams.azure.security import KeyVaults
from diagrams.azure.identity import ManagedIdentities
```

### Integration
```python
from diagrams.azure.integration import (
    ServiceBus,           # Service Bus
    EventHubs,            # Event Hubs
    LogicApps             # Logic Apps
)
```

### Monitoring
```python
from diagrams.azure.analytics import LogAnalyticsWorkspaces
from diagrams.azure.devops import ApplicationInsights
```

**Verificar disponibilidade**:
```bash
python -c "from diagrams.azure.network import *; print(dir())"
```

---

## Atributos de Estilo

### Cores Recomendadas (Hex)
```python
colors = {
    "frontend": "#E3F2FD",      # Azul claro
    "backend": "#F3E5F5",       # Roxo claro
    "database": "#FFF3E0",      # Laranja claro
    "storage": "#E0F2F1",       # Teal claro
    "network": "#FCE4EC",       # Rosa claro
    "security": "#FFEBEE",      # Vermelho claro
    "monitoring": "#F1F8E9"     # Verde claro
}
```

### Atributos de Cluster
```python
cluster_attr = {
    "fontsize": "13",           # Tamanho da fonte
    "bgcolor": "#E3F2FD",       # Cor de fundo
    "style": "rounded",         # Bordas arredondadas
    "margin": "15",             # Espaçamento interno
    "penwidth": "2"             # Espessura da borda
}
```

### Atributos de Edge (Conexão)
```python
from diagrams import Edge

# Simples
edge1 = Edge(label="HTTP 80")

# Com estilo
edge2 = Edge(label="SQL 1433", style="dashed")

# Colorida
edge3 = Edge(label="Secure", color="red", style="bold")
```

---

## Análise de Infrastructure-as-Code

### Terraform
```python
import re

def parse_terraform(filepath):
    """Extrair recursos de ficheiro .tf"""
    with open(filepath) as f:
        content = f.read()
    
    # Regex para encontrar blocos "resource"
    pattern = r'resource\s+"([^"]+)"\s+"([^"]+)"'
    resources = re.findall(pattern, content)
    
    return resources

# Usar
for resource_type, resource_name in parse_terraform("main.tf"):
    print(f"{resource_type}: {resource_name}")
```

### Modelo ARM
```python
import json

def parse_arm_template(filepath):
    """Extrair recursos de template ARM (JSON)"""
    with open(filepath) as f:
        template = json.load(f)
    
    resources = template.get("resources", [])
    return [(r["type"], r["name"]) for r in resources]

# Usar
for res_type, res_name in parse_arm_template("template.json"):
    print(f"{res_type}: {res_name}")
```

---

## Debug e Otimização

### Ver grafo antes de converter
```python
with Diagram("Debug", show=True):  # show=True abre PNG automaticamente
    # recursos
```

### Listar todos os ficheiros gerados
```bash
ls -lh diagrams/
```

### Inspecionar DOT
```bash
cat diagrams/meu_diagrama.dot | head -20
```

### Validar PNG foi criado
```bash
file diagrams/meu_diagrama.png
```

---

## Melhorias Progressivas

### Versão 1: Básica
```python
# Apenas nós e arestas simples
with Diagram("v1"):
    a = VM("A")
    b = VM("B")
    a >> b
```

### Versão 2: Com clusters
```python
# Agrupar por VNet/subnet
with Diagram("v2"):
    with Cluster("VNet"):
        a = VM("A")
        b = VM("B")
    a >> b
```

### Versão 3: Com cores
```python
# Adicionar codificação de cores
cluster_attr = {"bgcolor": "#E3F2FD"}
with Diagram("v3", graph_attr=graph_attr):
    with Cluster("VNet", graph_attr=cluster_attr):
        # recursos
```

### Versão 4: Com labels e estilo
```python
# Adicionar rótulos nas conexões
from diagrams import Edge

with Diagram("v4"):
    a >> Edge(label="Port 443") >> b
```

---

## Checklist para Novo Script

- [ ] Imports corretos (`from diagrams.azure.*)
- [ ] `graph_attr` definido
- [ ] Cores de cluster definidas
- [ ] Todos os recursos dentro de `with Diagram()`
- [ ] Arestas (`>>`) conectam recursos
- [ ] `outformat=["png", "dot"]` configurado
- [ ] `subprocess.run()` para converter para DRAWIO
- [ ] Script testado: `python script.py`
- [ ] Saída verificada em `diagrams/`
- [ ] Ficheiro `.drawio` editável no VS Code

---

## Próximos Passos

1. Crie `scripts/seu_diagrama.py`
2. Copie o template básico acima
3. Customize recursos e clusters
4. Execute: `python scripts/seu_diagrama.py`
5. Edite em Draw.io para refinamentos
6. Commit `.dot` para git (não `.png`/`.drawio`)

---

**Última atualização**: Dezembro 2025
