# Agentgateway MCP Lab

A read-only MCP backend for comparing Agentgateway tool authorization with Kubernetes RBAC. The server uses its Pod's ServiceAccount and exposes three namespaced list tools over Streamable HTTP on port 8000 at `/mcp`. Each tool returns only resource names. The Role grants listing Pods and Services in `agent-lab`. Deployment listing is intentionally outside the Role.

| File | Purpose |
| --- | --- |
| `server.py` | FastMCP backend with the three Kubernetes tools |
| `requirements.txt` | Pinned Python SDK versions |
| `Dockerfile` | Python 3.12 container running as a non-root user |
| `mcp-rbac.yaml` | Namespaced ServiceAccount, Role, and RoleBinding |
| `mcp-server.yaml` | Backend Deployment and ClusterIP Service |

The server expects an in-cluster ServiceAccount token and the `agent-lab` namespace. The Deployment references `ghcr.io/sf-matt/agentgateway-mcp-lab:v0.1.0`, built for Linux ARM64 and AMD64 by the image publishing workflow. The Agentgateway policy and its end-to-end walkthrough are still in development.

Use an isolated test cluster. The backend has no application-level authentication and is reachable by other workloads that can connect to its Service. Keep it off public ingress and remove the lab resources when you're done.
