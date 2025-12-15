from diagrams import Diagram, Cluster, Edge
from diagrams.onprem.client import Users

# Azure imports
from diagrams.azure.network import (
    VirtualNetworks,
    Subnets,
    ApplicationGateway,
    FrontDoors,
    Firewall,
    NetworkSecurityGroupsClassic,
    RouteTables,
    PrivateEndpoint,
)
from diagrams.azure.compute import AppServices, FunctionApps
from diagrams.azure.integration import ServiceBus
from diagrams.azure.database import SQLServers, SQLDatabases
from diagrams.azure.storage import StorageAccounts, BlobStorage
from diagrams.azure.security import KeyVaults
from diagrams.azure.analytics import LogAnalyticsWorkspaces
from diagrams.azure.devops import ApplicationInsights

import subprocess
from pathlib import Path


def render_drawio(dot_path: Path, drawio_path: Path) -> None:
    try:
        subprocess.run(
            [
                "graphviz2drawio",
                str(dot_path),
                str(drawio_path),
            ],
            check=True,
        )
    except subprocess.CalledProcessError:
        alt = Path(f"{dot_path.stem}.xml")
        if alt.exists():
            drawio_path.parent.mkdir(parents=True, exist_ok=True)
            alt.rename(drawio_path)
        else:
            subprocess.run(
                [
                    "graphviz2drawio",
                    dot_path.name,
                    drawio_path.name,
                ],
                check=True,
                cwd=str(dot_path.parent),
            )


def main():
    out_base = Path("diagrams/pdarc_reference_architecture")
    out_base.parent.mkdir(parents=True, exist_ok=True)

    graph_attr = {
        "splines": "ortho",
        "ranksep": "1.0",
        "nodesep": "0.8",
        "pad": "0.3",
        "fontname": "Arial",
    }

    subnet_attr_front = {
        "style": "filled",
        "color": "#90CAF9",
        "fillcolor": "#E3F2FD",
        "fontsize": "12",
        "margin": "15",
    }
    subnet_attr_back = {
        "style": "filled",
        "color": "#A5D6A7",
        "fillcolor": "#E8F5E9",
        "fontsize": "12",
        "margin": "15",
    }
    subnet_attr_data = {
        "style": "filled",
        "color": "#FFCC80",
        "fillcolor": "#FFF3E0",
        "fontsize": "12",
        "margin": "15",
    }

    with Diagram(
        "PDARC - Arquitetura de Referência (Azure)",
        filename=str(out_base),
        direction="TB",
        outformat=["png", "dot"],
        graph_attr=graph_attr,
        show=False,
    ):
        users = Users("Cidadãos / Usuários")

        # Topo: Front Door (fora da VNet)
        front_door = FrontDoors("fdx-prod-001")

        with Cluster('VNet "vnet-mec-prod-001" (10.10.0.0/16)'):
            # Firewall (sub-rede dedicada)
            with Cluster('Subnet "AzureFirewallSubnet" (10.10.0.0/26)'):
                azfw = Firewall("azfw-prod-001")

            # Tabela de rotas padrão apontando para o firewall
            route_table = RouteTables("udr-default-to-fw")
            route_table >> Edge(label="0.0.0.0/0") >> azfw

            # Sub-rede Frontend
            with Cluster('Subnet "snet-frontend" (10.10.1.0/24)') as snet_front:
                with Cluster("Frontend", graph_attr=subnet_attr_front):
                    nsg_front = NetworkSecurityGroupsClassic("nsg-frontend")
                    appgw = ApplicationGateway("agw-prod-001 (WAF)")
                    asp_front = AppServices("ASP-frontend")
                    webapp = AppServices("webapp-portal")

                # Default route via FW e NSG aplicado à sub-rede
                route_table >> appgw
                nsg_front >> appgw

            # Sub-rede Backend
            with Cluster('Subnet "snet-backend" (10.10.2.0/24)') as snet_back:
                with Cluster("Aplicação", graph_attr=subnet_attr_back):
                    nsg_back = NetworkSecurityGroupsClassic("nsg-backend")
                    asp_back = AppServices("ASP-backend-int")
                    api_backend = AppServices("api-pedidos")
                    func = FunctionApps("func-processamento")
                    sbus = ServiceBus("sb-ordens")

                route_table >> api_backend
                nsg_back >> api_backend

            # Sub-rede Dados
            with Cluster('Subnet "snet-data" (10.10.3.0/24)') as snet_data:
                with Cluster("Dados", graph_attr=subnet_attr_data):
                    nsg_data = NetworkSecurityGroupsClassic("nsg-data")
                    sql_server = SQLServers("sql-mec-prod")
                    sql_db = SQLDatabases("db-pedidos")
                    stg = StorageAccounts("stgpedidos")
                    blobs = BlobStorage("blob-evidencias")
                    kv = KeyVaults("kv-segredos")
                    pe_sql = PrivateEndpoint("pe-sql")
                    pe_stg = PrivateEndpoint("pe-stg")
                    pe_kv = PrivateEndpoint("pe-kv")

                route_table >> sql_server
                nsg_data >> sql_server
                sql_server >> sql_db
                pe_sql >> sql_server
                pe_stg >> stg
                pe_kv >> kv

            # Monitoramento (podem ser PaaS fora da VNet, mantidos logicamente aqui)
            la = LogAnalyticsWorkspaces("log-analytics")
            ai = ApplicationInsights("app-insights")

        # Conexões (instruções.md)
        users >> Edge(label="HTTPS") >> front_door
        front_door >> Edge(label="WAF TLS") >> appgw
        appgw >> Edge(label="HTTP/HTTPS") >> webapp
        webapp >> Edge(label="REST") >> api_backend
        api_backend >> Edge(label="ADO/ODBC via PE") >> sql_db
        api_backend >> Edge(label="SDK via PE") >> blobs

        func >> Edge(label="Topics/Queues") >> sbus
        sbus >> Edge(label="Consumers") >> api_backend
        func >> Edge(label="CRUD via PE") >> sql_db

        # Segredos e monitoramento
        webapp >> Edge(style="dashed", label="Secrets") >> kv
        api_backend >> Edge(style="dashed", label="Secrets") >> kv
        func >> Edge(style="dashed", label="Secrets") >> kv

        for comp in [webapp, api_backend, func, appgw]:
            comp >> Edge(style="dashed", label="Logs/Metrics") >> la
            comp >> Edge(style="dashed", label="APM") >> ai

        # Tráfego de saída: via Firewall
        for node in [appgw, api_backend, sql_server]:
            node >> Edge(style="dotted", label="Egress") >> azfw

    # Converter DOT → DRAWIO
    dot_file = out_base.with_suffix(".dot")
    drawio_file = out_base.with_suffix(".drawio")
    if dot_file.exists():
        render_drawio(dot_file, drawio_file)


if __name__ == "__main__":
    main()
