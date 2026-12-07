"""Detached sources for portable Workflow and Snippet Agent package exports."""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from models.agent_config_entities import AgentSoulConfig, WorkflowNodeJobConfig
from services.agent.dsl_entities import AgentPackageMetadata, AgentPackageWorkspaceSkill
from services.agent.package_export_store import AgentPackageExportSource


@dataclass(frozen=True, slots=True)
class WorkflowAgentYamlPackageSource:
    """Agent metadata, the bound Soul and its published Skills, without file payload references."""

    metadata: AgentPackageMetadata
    soul: AgentSoulConfig
    workspace_skills: tuple[AgentPackageWorkspaceSkill, ...]


@dataclass(frozen=True, slots=True)
class WorkflowAgentNodeExportBinding:
    """One native Agent node's persisted binding and validated node job.

    The source key pairs the Agent ID with the exact config snapshot ID recorded
    by the workflow version, rather than the Agent's current active version.
    """

    node_id: str
    source_key: tuple[str, str]
    binding_type: str
    node_job: WorkflowNodeJobConfig


@dataclass(frozen=True, slots=True)
class WorkflowAgentPackageExportData:
    """A detached graph and its ordered native Agent package sources.

    The graph is an independent copy owned by the export operation. Bindings
    follow graph order; package sources are indexed by distinct Agent/snapshot
    pairs and contain only the metadata required by the requested format.
    """

    graph: dict[str, Any]
    bindings: tuple[WorkflowAgentNodeExportBinding, ...]
    packages: Mapping[tuple[str, str], WorkflowAgentYamlPackageSource | AgentPackageExportSource]
