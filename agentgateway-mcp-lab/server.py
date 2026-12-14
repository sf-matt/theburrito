from kubernetes import client, config
from mcp.server.fastmcp import FastMCP

config.load_incluster_config()

core = client.CoreV1Api()
apps = client.AppsV1Api()

namespace = "agent-lab"

mcp = FastMCP(
    "kubernetes-mcp",
    host="0.0.0.0",
    port=8000,
    stateless_http=True,
)


@mcp.tool()
def list_pods() -> list[str]:
    """List Pods in the lab namespace."""
    print("Calling list_pods", flush=True)
    return [p.metadata.name for p in core.list_namespaced_pod(namespace).items]


@mcp.tool()
def list_services() -> list[str]:
    """List Services in the lab namespace."""
    print("Calling list_services", flush=True)
    return [s.metadata.name for s in core.list_namespaced_service(namespace).items]


@mcp.tool()
def list_deployments() -> list[str]:
    """List Deployments in the lab namespace."""
    print("Calling list_deployments", flush=True)
    return [d.metadata.name for d in apps.list_namespaced_deployment(namespace).items]


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
