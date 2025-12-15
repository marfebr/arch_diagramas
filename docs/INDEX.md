# 📚 Documentação do Projeto

Índice de documentação completo para o projeto **Azure Architecture Diagrams**.

---

## 🚀 Início Rápido

Novo no projeto? Comece por aqui:

1. **[README.md](../README.md)** - Visão geral e quickstart
2. **[devcontainer-setup.md](devcontainer-setup.md)** - Configurar Dev Container (recomendado)
3. **[quick-commands.md](quick-commands.md)** - Comandos mais comuns

---

## 📖 Documentação Completa

### 1. **agent.md** - Instruções do Agente
Documentação principal do projeto, incluindo:
- ✓ Configuração de ambiente (Dev Container)
- ✓ Estrutura de ficheiros
- ✓ Fluxo de trabalho de geração
- ✓ Análise de Infrastructure-as-Code
- ✓ Codificação por cores
- ✓ Importações comuns de ícones
- ✓ Resolução de problemas
- ✓ Exemplos de diagramas criados

**Ler quando**: Necessita compreender o fluxo completo ou debugar problemas.

### 2. **devcontainer-setup.md** - Configuração do Dev Container
Guia detalhado sobre Dev Container Docker:
- ✓ O que é Dev Container?
- ✓ Requisitos pré-requisitos
- ✓ Primeira inicialização
- ✓ Uso diário
- ✓ Troubleshooting
- ✓ Gerenciar containers
- ✓ Dicas e truques
- ✓ Ficheiros de configuração

**Ler quando**: Problemas com Docker, container não inicia, ou quer otimizar performance.

### 3. **quick-commands.md** - Guia Rápido de Comandos
Referência rápida para comandos mais comuns:
- ✓ Iniciação e setup
- ✓ Gerar diagramas
- ✓ Converter entre formatos
- ✓ Inspecionar e debugar
- ✓ Editar em Draw.io
- ✓ Limpeza e maintenance
- ✓ Troubleshooting rápido
- ✓ Gerenciar dependências
- ✓ Atalhos VS Code

**Ler quando**: Necessita executar comandos específicos rapidamente.

### 4. **creating-scripts.md** - Criar Novos Scripts de Diagrama
Guia completo para desenvolvimento de novos scripts:
- ✓ Estrutura básica de script
- ✓ Padrões comuns
- ✓ Ícones disponíveis (Compute, Network, Database, etc)
- ✓ Atributos de estilo e cores
- ✓ Análise de Infrastructure-as-Code
- ✓ Debug e otimização
- ✓ Melhorias progressivas
- ✓ Checklist

**Ler quando**: Vai criar novo script de diagrama ou adicionar recursos.

### 6. **GIT-AND-TEXT.md** - Análise de Git e Texto
Guia para gerar diagramas a partir de repositórios Git e descrições em texto natural:
- ✓ Análise automática de repositórios Git
- ✓ Clone remoto vs local
- ✓ Agrupamento por provedor/camada
- ✓ Descrição em texto natural (Markdown, YAML, ASCII)
- ✓ Detecção automática de provedor
- ✓ Exemplos práticos

**Ler quando**: Quer gerar diagrama a partir de descrição ou repositório Git.

### 7. **MULTI-CLOUD.md** - Suporte Multi-Cloud e Híbrido
Documentação completa sobre múltiplos provedores de cloud:
- ✓ Detecção automática de provedor (Azure, AWS, GCP, On-Prem)
- ✓ Análise Terraform multi-cloud
- ✓ CloudFormation (AWS)
- ✓ Pulumi (multi-cloud)
- ✓ Arquitetura híbrida
- ✓ Mapeamento de ícones por provedor
- ✓ Exemplos multi-cloud

**Ler quando**: Trabalha com múltiplos provedores de cloud ou arquitetura híbrida.

---

## 🎯 Guias por Tarefa

### Tenho um novo projeto - Por onde começo?

```
1. README.md - Entender visão geral
   ↓
2. devcontainer-setup.md - Setup ambiente
   ↓
3. quick-commands.md - Ver comandos
   ↓
4. Executar: python scripts/contoso_architecture.py
   ↓
5. Editar em Draw.io
```

### Quero criar um novo diagrama

```
1. creating-scripts.md - Template e padrões
   ↓
2. agent.md - Ver ícones disponíveis
   ↓
3. Copiar template em scripts/novo_diagrama.py
   ↓
4. Executar: python scripts/novo_diagrama.py
   ↓
5. Refinar em Draw.io
```

### Tenho um Terraform/Bicep/ARM que quer diagrama

```
1. quick-commands.md - Ver exemplos
   ↓
2. agent.md - Seção "Análise de Infrastructure-as-Code"
   ↓
3. creating-scripts.md - Exemplos de parsing
   ↓
4. Executar script apropriado
```

### Encontrei um erro - Como debugo?

```
1. agent.md - Seção "Resolução de Problemas"
   ↓
2. devcontainer-setup.md - Troubleshooting Dev Container
   ↓
3. quick-commands.md - Comandos de debug
   ↓
4. Verificar logs: python script.py 2>&1 | tee output.log
```

---

## 📋 Ficheiros Documentação

```
docs/
├── INDEX.md                    # Este ficheiro - Índice de documentação
├── agent.md                    # Instruções completas do agente
├── devcontainer-setup.md       # Configuração Docker
├── quick-commands.md           # Referência rápida de comandos
├── creating-scripts.md         # Guia para criar novos scripts
└── instructions.md             # Instruções de scripts específicos
```

---

## 🔍 Buscar por Tópico

### Dev Container & Setup
- [devcontainer-setup.md](devcontainer-setup.md)
- [agent.md#configuração-do-ambiente-com-dev-container](agent.md#configuração-do-ambiente-com-dev-container)

### Gerar Diagramas
- [quick-commands.md#gerar-diagramas](quick-commands.md#gerar-diagramas)
- [agent.md#fluxo-de-trabalho-de-geração-de-diagramas](agent.md#fluxo-de-trabalho-de-geração-de-diagramas)
- [creating-scripts.md](creating-scripts.md)

### Ícones Azure Disponíveis
- [agent.md#importações-comuns-de-ícones-azure](agent.md#importações-comuns-de-ícones-azure)
- [creating-scripts.md#ícones-disponíveis](creating-scripts.md#ícones-disponíveis)

### Análise de Infrastructure-as-Code
- [agent.md#análise-de-infrastructure-as-code](agent.md#análise-de-infrastructure-as-code)
- [creating-scripts.md#análise-de-infrastructure-as-code](creating-scripts.md#análise-de-infrastructure-as-code)

### Troubleshooting
- [agent.md#resolução-de-problemas](agent.md#resolução-de-problemas)
- [devcontainer-setup.md#troubleshooting](devcontainer-setup.md#troubleshooting)
- [quick-commands.md#-troubleshooting-rápido](quick-commands.md#-troubleshooting-rápido)

### Cores e Estilo
- [agent.md#codificação-por-cores-para-camadas](agent.md#codificação-por-cores-para-camadas)
- [creating-scripts.md#atributos-de-estilo](creating-scripts.md#atributos-de-estilo)

### Editar Diagramas
- [quick-commands.md#-editar-em-drawio](quick-commands.md#-editar-em-drawio)
- [README.md](../README.md) - Seção "Editar Diagrama"

---

## 💻 Exemplos e Referência

### Templates de Script
Veja [creating-scripts.md#estrutura-básica](creating-scripts.md#estrutura-básica)

### Padrões Comuns
- Linear simples
- Arquitetura em 3 camadas
- Load balanced
- Múltiplas conexões

Veja [creating-scripts.md#padrões-comuns](creating-scripts.md#padrões-comuns)

### Exemplos de Execução
Veja [quick-commands.md#-gerar-diagramas](quick-commands.md#-gerar-diagramas)

---

## 🔗 Referências Externas

### Bibliotecas & Ferramentas
- [diagrams.mingrammer.com](https://diagrams.mingrammer.com/) - Documentação Diagrams
- [draw.io](https://www.draw.io/) - Editor de diagramas
- [graphviz.org](https://graphviz.org/) - Visualização de gráficos
- [Docker](https://www.docker.com/) - Containerização

### Documentação Azure
- [Microsoft Azure Architecture](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Icons & Symbols](https://learn.microsoft.com/en-us/azure/architecture/icons)

### Python
- [Python 3.13 Docs](https://docs.python.org/3.13/)

---

## 📝 Versão e Histórico

| Versão | Data | Alterações |
|--------|------|-----------|
| 1.0 | Dez 2025 | Versão inicial com Dev Container |
| - | - | Conversão de venv local para Docker |
| - | - | Documentação completa |

---

## ❓ Perguntas Frequentes

**P: Onde começo se sou novo?**  
R: Leia [README.md](../README.md) depois [devcontainer-setup.md](devcontainer-setup.md)

**P: Como crio um novo diagrama?**  
R: Veja [creating-scripts.md](creating-scripts.md)

**P: Qual é a diferença entre .png, .dot e .drawio?**  
R: Veja [agent.md#arquivos-de-saída](agent.md#arquivos-de-saída)

**P: Docker não funciona no meu Windows?**  
R: Veja [devcontainer-setup.md#troubleshooting](devcontainer-setup.md#troubleshooting)

**P: Posso trabalhar sem Dev Container?**  
R: Sim, mas recomenda-se. Veja [agent.md#configuração-do-ambiente-com-dev-container](agent.md#configuração-do-ambiente-com-dev-container) para instruções locais.

---

## 📞 Suporte

Se encontrar problema não documentado:

1. Procure no ficheiro relevante (agent.md, devcontainer-setup.md, etc)
2. Verifique [agent.md#resolução-de-problemas](agent.md#resolução-de-problemas)
3. Verifique logs: `python script.py 2>&1 | tee output.log`
4. Reconstrua container: `Dev Containers: Rebuild Container`

---

**Última atualização**: Dezembro 2025  
**Mantido por**: Equipa de Arquitetura  
**Versão Python**: 3.13 | **GraphViz**: 14.0+
