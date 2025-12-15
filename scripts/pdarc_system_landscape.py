from diagrams import Diagram, Cluster, Edge
from diagrams.onprem.client import Users
from diagrams.onprem.compute import Server
from diagrams.onprem.queue import RabbitMQ
from diagrams.azure.integration import ServiceBus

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
        # Fallback: some versions output <name>.xml in CWD
        alt = Path(f"{dot_path.stem}.xml")
        if alt.exists():
            drawio_path.parent.mkdir(parents=True, exist_ok=True)
            alt.rename(drawio_path)
        else:
            # Retry from DOT directory with filenames only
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
    out_base = Path("diagrams/pdarc_system_landscape")
    out_base.parent.mkdir(parents=True, exist_ok=True)

    graph_attr = {
        "splines": "ortho",
        "ranksep": "1.0",
        "nodesep": "0.9",
        "fontname": "Arial",
        "pad": "0.3",
    }

    with Diagram(
        "PDARC - Cenário de Sistemas e Integrações (Landscape)",
        filename=str(out_base),
        direction="LR",
        outformat=["png", "dot"],
        graph_attr=graph_attr,
        show=False,
    ):
        citizens = Users("Cidadãos")

        with Cluster("MEC - Sistemas Principais"):
            siglas = Server("SIGLAS")
            prouni = Server("ProUni - Gestão")
            emec = Server("e-MEC")
            painel_bi = Server("Painel de BI")
            leg_monolith = Server("Legado Monolítico")

        with Cluster("Autenticação e Autorização"):
            govbr = Server("gov.br (Auth)")
            segmec = Server("SEGMEC (AuthZ)")

        with Cluster("Integração e Mensageria"):
            bus = ServiceBus("Service Bus")
            mq = RabbitMQ("Filas (RabbitMQ)")

        with Cluster("Troca de Arquivos"):
            sftp = Server("SFTP/FTP")

        # Principais fluxos e integrações
        citizens >> Edge(label="Acesso Web/API") >> prouni
        prouni >> Edge(label="REST") >> emec
        prouni >> Edge(label="SOAP") >> leg_monolith
        prouni >> Edge(label="SFTP") >> sftp
        prouni >> Edge(label="Eventos/Queues") >> bus
        prouni >> Edge(label="Queues") >> mq

        emec >> Edge(label="REST") >> siglas
        emec >> Edge(label="ETL") >> painel_bi
        leg_monolith >> Edge(label="ETL/SFTP") >> painel_bi

        # Autenticação/Autorização
        citizens >> Edge(style="dashed", label="OIDC/SAML") >> govbr
        prouni >> Edge(style="dashed", label="AuthZ") >> segmec
        emec >> Edge(style="dashed", label="AuthZ") >> segmec

    dot_file = out_base.with_suffix(".dot")
    drawio_file = out_base.with_suffix(".drawio")
    if dot_file.exists():
        render_drawio(dot_file, drawio_file)


if __name__ == "__main__":
    main()
