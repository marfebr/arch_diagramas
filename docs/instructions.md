Crie um diagrama de arquitetura.
Contendo:
1. Provedor, assinatura, ou onpremisses, camda de rede, camada web, camada de aplicação, camada de dados e monitoramento.

Recursos:

1. **Rede**
   - VNET "`Nome da rede`" (`Endereço IP`)
      - Exemplo:
         - VNet: "vnet-contoso-auea-001" (10.10.0.0/16)
   - Sub-redes:
     - "snet-frontend" (10.10.1.0/24)
     - "snet-backend" (10.10.2.0/24)
     - "snet-data" (10.10.3.0/24)
   - Firewall: "`Nome do firewall"
   - NSGs para cada sub-rede
   - Tabela de rotas com rota padrão para o Firewall

2. **Camada Web**
   - Front Door: "`Nome`"
   - Application Gateway (WAF): "`Nome`" na sub-rede frontend
   - Plano do Serviço de Aplicativo: "`Nome`"
   - Aplicativo Web: "`nome`"

3. **Camada de Aplicação**
   - Plano do Serviço de Aplicativo Interno: "`nome`"
   - Serviço de Aplicativo Backend: "`nome`"
   - Aplicativo de Função do Azure: "`nome`"
   - Barramento de Serviço do Azure: "`Nome`"

4. **Camada de Dados**
   - Tipo de Banco PostgreSQL, MariaDB. SQl Server, Oracle, etc: "NomeDB"
   - Banco de Dados SQL(database): "`nome do database`"
   - Conta de Armazenamento: "`nome da conta`"
   

5. **Monitoramento**
   - Workspace do Log Analytics: "`nome`"
   - Application Insights: "`nome`"

Conexões:
- Usuários → Front Door → Application Gateway → Aplicativo Web
- Aplicativo Web → API de Pedidos
- API de Pedidos → Banco de Dados SQL e Armazenamento (pontos de extremidade privados)
- Aplicativo de Função → Barramento de Serviço → SQL
- Todos os aplicativos → Key Vault para segredos
- Todos os recursos → Log Analytics
- Todo tráfego de saída → Azure Firewall

Regras de layout:
- Topo: Usuários + Front Door
- Abaixo: Application Gateway
- Meio: Aplicativo Web + API Backend
- Lado direito: Aplicativo de Função + Barramento de Serviço
- Parte inferior: Camada de dados (SQL, Armazenamento, Key Vault)
- Inferior esquerdo: Firewall
- Inferior centro: Recursos de monitoramento
- Coloque tudo dentro de uma única caixa VNet com limites de sub-rede.
- Identifique os tipos de elementos

Formato de saída necessário:
- Liste cada contêiner (VNet, cada sub-rede)
- Liste cada recurso com rótulos
- Liste as setas e conexões
- Torne as instruções de layout claras
- Use ícones para cada recurso seguindo as instruções de ícones acima

---

## Referências de Classes (Azure) — biblioteca `diagrams`

Use os nomes exatos das classes abaixo (sensível a maiúsculas). Exemplos principais usados nos scripts PDARC:

- Rede (`diagrams.azure.network`):
  - `FrontDoors`, `ApplicationGateway`, `Firewall`, `NetworkSecurityGroupsClassic`, `RouteTables`, `Subnets`, `PrivateEndpoint`
- Compute (`diagrams.azure.compute`):
  - `AppServices`, `FunctionApps`
- Integração (`diagrams.azure.integration`):
  - `ServiceBus`
- Banco de Dados (`diagrams.azure.database`):
  - `SQLServers`, `SQLDatabases`
- Armazenamento (`diagrams.azure.storage`):
  - `StorageAccounts`, `BlobStorage`
- Segurança (`diagrams.azure.security`):
  - `KeyVaults`
- Monitoramento/Analytics:
  - `LogAnalyticsWorkspaces` (em `diagrams.azure.analytics`)
  - `ApplicationInsights` (em `diagrams.azure.devops`)

Valide rapidamente os nomes disponíveis via introspecção:
```python
from diagrams.azure import network
print([x for x in dir(network) if not x.startswith('_')])
```

## Conversão DOT → Draw.io (fallback .xml)

Algumas versões de `graphviz2drawio` podem gerar um arquivo `.xml` em vez de `.drawio`.
Caso isso ocorra:
- Renomeie `<nome>.xml` para `<nome>.drawio`, ou
- Reexecute o conversor a partir do diretório do `.dot`:

```bash
graphviz2drawio <arquivo>.dot -o <arquivo>.drawio
# ou
(cd diagrams && graphviz2drawio <arquivo>.dot -o <arquivo>.drawio)
```

Dica: Mantenha sempre a saída `.dot` versionada; ela permite regenerar `.png` e `.drawio` facilmente.