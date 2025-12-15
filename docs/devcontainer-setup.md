# Configuração do Dev Container

## O que é um Dev Container?

Um Dev Container (Development Container) é um ambiente Docker pré-configurado que contém todas as ferramentas e dependências necessárias para o projeto. Oferece:

- **Consistência**: Mesmo ambiente em Windows, Mac e Linux
- **Zero Setup**: Sem instalação manual de Python, GraphViz, etc.
- **Isolamento**: Não afeta o sistema ou outros projetos
- **Reproducibilidade**: Qualquer pessoa pode clonar e executar imediatamente

---

## Requisitos Pré-requisitos

1. **VS Code** (1.76+)
2. **Docker Desktop** instalado e em execução
3. **Dev Containers Extension** (geralmente auto-instalado com VS Code)

### Verificar Instalação
```powershell
# Verifique se Docker está em execução
docker --version

# Resultado esperado: Docker version 24.0.0+ ou similar
```

---

## Primeira Inicialização

### Passo 1: Abrir no Container
1. Abra o projeto `arch-diagrams` no VS Code
2. Clique no botão no canto inferior esquerdo (verde com símbolo `><`)
3. Selecione "Reopen in Container"
4. **OU** use `Ctrl+Shift+P` → "Dev Containers: Reopen in Container"

### Passo 2: Aguardar Build
- A primeira vez leva 2-5 minutos
- VS Code mostra progresso na janela "Dev Container: Building"
- Será instalado:
  - Python 3.13
  - GraphViz
  - Todas as dependências do `pyproject.toml`
  - Extensões VS Code

### Passo 3: Confirmação
Quando pronto, verá no canto inferior esquerdo:
```
Dev Container: Azure Architecture Diagrams
```

---

## Uso Diário

### Terminal Integrado
Abra o Terminal Integrado (`Ctrl+` ou `View → Terminal`):
- **Já está dentro do container**
- Python, GraphViz, e todas as ferramentas disponíveis
- Nenhuma ativação de virtualenv necessária

### Executar Scripts
```bash
# Exemplo: gerar diagrama Contoso
python scripts/contoso_architecture.py

# Verificar saídas
ls diagrams/
```

### Editar Diagramas
1. Clique no ficheiro `.drawio` no Explorer
2. Abre-se no Draw.io integrado
3. Edite e salve normalmente

### Instalar Novas Dependências
Se adicionar pacotes ao `pyproject.toml`:
```bash
pip install -e .

# Ou manualmente
pip install <package_name>
```

---

## Troubleshooting

### Container Não Inicia
**Solução**:
1. Certifique-se que Docker Desktop está em execução
2. Reconstrua: `Dev Containers: Rebuild Container` (Palette de Comandos)

### "Command not found: python"
**Solução**:
- Confirme que está DENTRO do container (canto inferior esquerdo mostra "Dev Container:")
- Se não estiver: `Dev Containers: Reopen in Container`

### "Cannot import diagrams"
**Solução**:
1. Certifique-se que `pip install -e .` foi executado
2. Reexecute: `pip install -e .`

### Espaço em Disco Cheio
**Solução**: Limpar containers inutilizados
```bash
docker system prune -a
```

---

## Gerenciar Containers

### Ver Containers em Execução
```powershell
docker ps
```

### Parar Container
- Feche VS Code ou use `Dev Containers: Close Remote Connection`

### Apagar Container (para limpeza)
```powershell
docker ps -a  # listar
docker remove <container_id>
```

### Reconstruir do Zero
No VS Code: `Dev Containers: Rebuild Container`

---

## Dicas e Truques

### Sincronizar com Host (Ficheiros)
- Os ficheiros são mapeados automaticamente via "mounts" na config
- Edições no host aparecem imediatamente no container
- Edições no container aparecem imediatamente no host

### Performance em Windows
O dev container usa WSL2 para melhor performance:
- Docker Desktop → Settings → Resources → WSL Integration
- Certifique-se que "Enable integration with my default WSL distro" está ativado

### Executar Comando do Host
Se precisar executar algo no host (fora do container):
```powershell
# No terminal do VS Code, use Ctrl+` para alternar
# Ou abra novo terminal PowerShell nativo
```

### Copiar Ficheiros entre Host e Container
```bash
# Dentro do container
# Os ficheiros estão em /workspace (mapeado)
cp /workspace/ficheiro.txt ~/
```

---

## Ficheiros de Configuração

### `.devcontainer/devcontainer.json`
Define:
- Qual imagem usar (Python 3.13)
- Features extras (Git, GitHub CLI, etc)
- Extensões VS Code para instalar
- Comando pós-criação (instalar dependências)
- Mounts (ficheiros compartilhados)

### `pyproject.toml`
Define:
- Nome e versão do projeto
- Dependências Python
- Metadados do projeto

---

## Próximos Passos

1. **Ler `agent.md`** para entender o fluxo de geração de diagramas
2. **Executar um script de exemplo**: `python scripts/contoso_architecture.py`
3. **Editar no Draw.io**: Abrir o `.drawio` gerado
4. **Analisar Infrastructure-as-Code**: Use scripts Terraform/Bicep/ARM

---
