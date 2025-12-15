# Guia Rápido de Comandos

Referência rápida para comandos comuns dentro do dev container.

## 🚀 Iniciação

```bash
# Verificar Python e dependências
python --version
pip list | grep diagrams

# Instalar dependências (se necessário)
pip install -e .
```

---

## 📊 Gerar Diagramas

### Exemplos Básicos
```bash
# Contoso Architecture (exemplo completo)
python scripts/contoso_architecture.py

# Terraform demo
python scripts/terraform_to_diagram.py "terraform-demo/main.tf" "sc_demo_arch"

# Bicep lab01
python scripts/bicep_lab01_diagram.py

# ARM (IIS + SQL 3 camadas)
python scripts/arm_iis_sql_diagram.py
```

### Verificar Saídas
```bash
# Listar todos os diagramas gerados
ls -la diagrams/

# Mostrar ficheiros PNG
ls diagrams/*.png

# Ver tamanhos
du -sh diagrams/*
```

---

## 🔄 Converter entre Formatos

### DOT → PNG (já feito automaticamente)
Se precisar converter manualmente:
```bash
dot -Tpng diagrams/meu_diagrama.dot -o diagrams/meu_diagrama.png
```

### DOT → DRAWIO
```bash
graphviz2drawio diagrams/meu_diagrama.dot -o diagrams/meu_diagrama.drawio
```

### DRAWIO → PNG
```bash
# Se tiver drawio CLI instalado
drawio --export --type png diagrams/meu_diagrama.drawio
```

---

## 🔍 Inspecionar e Debugar

### Ver ícones disponíveis (Azure)
```bash
python -c "from diagrams.azure import network; print([x for x in dir(network) if not x.startswith('_')])"
```

### Ver estrutura de um ficheiro Terraform
```bash
cat terraform-demo/main.tf | grep "^resource"
```

### Validar JSON de modelo ARM
```bash
python -c "import json; json.load(open('template.json'))"
```

### Ver conteúdo DOT
```bash
cat diagrams/meu_diagrama.dot
```

---

## 📝 Editar em Draw.io

Dentro do VS Code:
1. Clique no ficheiro `.drawio` no Explorer
2. Abre-se no Draw.io integrado
3. Edite livremente
4. `Ctrl+S` para guardar

---

## 🧹 Limpeza

### Remover todos os diagramas gerados
```bash
rm -rf diagrams/*.png diagrams/*.dot diagrams/*.drawio
```

### Manter apenas DOT (mais leve para git)
```bash
rm diagrams/*.png diagrams/*.drawio
```

### Resetar para estado limpo
```bash
rm -rf diagrams/*
git add -A
git commit -m "Clean generated diagrams"
```

---

## 🔧 Troubleshooting Rápido

### "Module not found: diagrams"
```bash
pip install -e .
```

### "Command not found: graphviz2drawio"
```bash
pip install graphviz2drawio
```

### "ExecutableNotFound: 'dot'"
Dentro do container? Deveria estar pronto. Se não:
```bash
apt-get update && apt-get install -y graphviz
```

### Ver logs de erro completos
```bash
python scripts/seu_script.py 2>&1 | tee output.log
```

---

## 📚 Exemplos de Scripts

### Template Básico
```python
from diagrams import Diagram, Cluster, Edge
from diagrams.azure.compute import VM
from diagrams.azure.network import VirtualNetworks

with Diagram("Meu Diagrama", show=False, outformat=["png", "dot"]):
    with Cluster("VNet"):
        vnet = VirtualNetworks("VNet-001")
        vm1 = VM("VM-Web")
        vm2 = VM("VM-DB")
    
    vnet >> vm1 >> vm2
```

### Executar
```bash
python seu_script.py
```

---

## 📦 Gerir Dependências

### Listar instaladas
```bash
pip list
```

### Procurar pacote
```bash
pip search diagrams  # (deprecated no pip)
# Melhor: pip index versions diagrams
```

### Atualizar dependência
```bash
pip install --upgrade diagrams
```

### Guardar estado exato
```bash
pip freeze > requirements-exact.txt
```

---

## 🔗 Links Úteis

- Icones Azure Diagrams: https://diagrams.mingrammer.com/docs/reference/azure
- Draw.io docs: https://www.diagrams.net/
- Graphviz manual: https://graphviz.org/doc/info/
- Python docs: https://docs.python.org/3.13/

---

## ⌨️ Atalhos VS Code (Dev Container)

| Atalho | Ação |
|--------|------|
| `Ctrl+` ` | Abrir/fechar terminal integrado |
| `Ctrl+Shift+P` | Palette de Comandos |
| `Ctrl+S` | Guardar ficheiro |
| `Ctrl+/` | Comentar/descomentar |
| `F5` | Executar/Debug Python |
| `Shift+Alt+F` | Formatar código (ruff) |

---

## 💾 Ficheiro de Trabalho

Se estiver a trabalhar num script novo:

```python
#!/usr/bin/env python3
"""
Descrição breve do diagrama.
"""

from diagrams import Diagram, Cluster, Edge
from diagrams.azure.compute import VM
from diagrams.azure.network import VirtualNetworks, Subnets, LoadBalancers
from diagrams.azure.database import SQLDatabases

# Atributos de gráfico
graph_attr = {
    "splines": "ortho",
    "nodesep": "0.8",
    "ranksep": "1.2",
    "fontsize": "14",
    "bgcolor": "white",
    "pad": "0.5"
}

# Cores para clusters
vnet_attr = {"bgcolor": "#E3F2FD", "style": "rounded", "margin": "15"}

# Criar diagrama
with Diagram("Meu Diagrama Azure", show=False, outformat=["png", "dot"], graph_attr=graph_attr):
    with Cluster("Rede Virtual", graph_attr=vnet_attr):
        vnet = VirtualNetworks("VNet-001")
        # ... adicionar recursos
    
    # ... criar conexões

# Script finaliza automaticamente
```

---

**Última atualização**: Dezembro 2025
