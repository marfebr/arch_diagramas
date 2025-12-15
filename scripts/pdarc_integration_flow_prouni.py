from diagrams import Diagram, Cluster, Edge
from diagrams.onprem.client import Users
from diagrams.azure.network import FrontDoors, ApplicationGateway
from diagrams.onprem.compute import Server
from diagrams.azure.integration import ServiceBus
from diagrams.azure.database import SQLServers, SQLDatabases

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
    out_base = Path("diagrams/pdarc_integration_flow_prouni")
    out_base.parent.mkdir(parents=True, exist_ok=True)

    graph_attr = {
        "splines": "ortho",
        "ranksep": "1.0",
        "nodesep": "0.9",
        "fontname": "Arial",
        "pad": "0.3",
    }

    with Diagram(
        "Fluxo de Inscrição ProUni - Integrações Chave",
        filename=str(out_base),
        direction="TB",
        outformat=["png", "dot"],
        graph_attr=graph_attr,
        show=False,
    ):
        user = Users("Cidadão")
        fd = FrontDoors("Front Door")
        agw = ApplicationGateway("App Gateway (WAF)")

        with Cluster("Aplicações MEC"):
            portal = Server("Portal ProUni")
            prouni = Server("ProUni - Gestão")
            emec = Server("e-MEC")

        with Cluster("Serviços de Apoio"):
            sbus = ServiceBus("Service Bus")
            sqlsrv = SQLServers("SQL Server")
            sqldb = SQLDatabases("db-prouni")

        with Cluster("Identidade e Autorização"):
            govbr = Server("gov.br (Auth)")
            segmec = Server("SEGMEC (AuthZ)")

        # Fluxo principal
        user >> Edge(label="HTTPS") >> fd >> Edge(label="TLS/WAF") >> agw
        agw >> Edge(label="HTTP/HTTPS") >> portal
        portal >> Edge(style="dashed", label="OIDC/SAML") >> govbr
        portal >> Edge(label="REST") >> prouni
        prouni >> Edge(style="dashed", label="AuthZ") >> segmec
        prouni >> Edge(label="REST") >> emec

        # Processos assíncronos e dados
        prouni >> Edge(label="Eventos/Queues") >> sbus
        sbus >> Edge(label="Assinantes") >> emec
        prouni >> Edge(label="CRUD") >> sqldb

    dot_file = out_base.with_suffix(".dot")
    drawio_file = out_base.with_suffix(".drawio")
    if dot_file.exists():
        render_drawio(dot_file, drawio_file)


if __name__ == "__main__":
    main()
