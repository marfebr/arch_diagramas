from diagrams import Diagram, Cluster, Edge
from diagrams.azure.database import SQLServers, SQLDatabases
from diagrams.azure.integration import ServiceBus
from diagrams.onprem.compute import Server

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
    out_base = Path("diagrams/pdarc_data_model_corporate")
    out_base.parent.mkdir(parents=True, exist_ok=True)

    graph_attr = {
        "splines": "ortho",
        "ranksep": "1.0",
        "nodesep": "0.9",
        "fontname": "Arial",
        "pad": "0.3",
    }

    with Diagram(
        "Modelo de Dados Corporativo & Systems of Record",
        filename=str(out_base),
        direction="LR",
        outformat=["png", "dot"],
        graph_attr=graph_attr,
        show=False,
    ):
        hub = ServiceBus("Integration Hub\n(EDA/Event Bus)")

        with Cluster("Domínio: Usuários"):
            usr_svr = SQLServers("SoR-Usuarios")
            usr_db = SQLDatabases("db-usuarios")
            usr_svr >> usr_db
            cons_siglas = Server("SIGLAS (Consumer)")
            cons_portal = Server("Portal Cidadão")
            usr_db >> Edge(label="Pub/Sub") >> hub
            hub >> Edge(label="Usuários") >> cons_siglas
            hub >> Edge(label="Usuários") >> cons_portal

        with Cluster("Domínio: Serviços"):
            svc_svr = SQLServers("SoR-Servicos")
            svc_db = SQLDatabases("db-servicos")
            svc_svr >> svc_db
            cons_prouni = Server("ProUni - Gestão")
            cons_emec = Server("e-MEC")
            svc_db >> Edge(label="Pub/Sub") >> hub
            hub >> Edge(label="Serviços") >> cons_prouni
            hub >> Edge(label="Serviços") >> cons_emec

        with Cluster("Domínio: Produto"):
            prod_svr = SQLServers("SoR-Produto")
            prod_db = SQLDatabases("db-produto")
            prod_svr >> prod_db
            cons_bi = Server("Painel de BI")
            cons_legacy = Server("Legado")
            prod_db >> Edge(label="Pub/Sub") >> hub
            hub >> Edge(label="Produto") >> cons_bi
            hub >> Edge(label="Produto") >> cons_legacy

    dot_file = out_base.with_suffix(".dot")
    drawio_file = out_base.with_suffix(".drawio")
    if dot_file.exists():
        render_drawio(dot_file, drawio_file)


if __name__ == "__main__":
    main()
