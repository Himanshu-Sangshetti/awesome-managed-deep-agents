"""Schedules for playbooks: run one on repeat for the person who asked, list them, stop them.

Each schedule belongs to that person and runs as them, in a new DM message each time.
Docs: https://docs.langchain.com/langsmith/python/managed-deep-agents-schedules
"""

import re

from langchain.tools import tool
from managed_deepagents import ManagedDeepAgentRuntime, ScheduleNotFoundError

_NAME = re.compile(r"[a-z0-9][a-z0-9-]*")


def _owner(runtime: ManagedDeepAgentRuntime) -> dict:
    """The person in this run, or the agent when there is none."""
    info = runtime.server_info
    principal = info.principal if info else None
    if principal is not None and principal.kind == "person":
        return {"type": "user"}
    return {"type": "agent"}


@tool
async def schedule_playbook(
    playbook: str, cron: str, runtime: ManagedDeepAgentRuntime, tz: str = "UTC"
) -> str:
    """Run a playbook on repeat for this person.

    playbook: its name, such as pipeline-review.
    cron: 5-field cron, at most hourly, such as "0 8 * * 1" for Mondays at 8.
    tz: the person's IANA timezone, such as America/New_York.
    """
    if not _NAME.fullmatch(playbook):
        return "Give the playbook's lowercase name, such as pipeline-review."
    item = await runtime.schedules.create(
        owner=_owner(runtime),
        cron=cron,
        timezone=tz,
        new_thread=True,
        prompt=f"Run the {playbook} playbook with the settings in "
        f"/memories/user/playbooks/{playbook}.md.",
        metadata={"kind": "playbook", "playbook": playbook},
    )
    return f"Scheduled {item['id']}."


@tool
async def list_playbook_schedules(runtime: ManagedDeepAgentRuntime) -> str:
    """List this person's playbook schedules."""
    items = (await runtime.schedules.list(owner=_owner(runtime), limit=100))["items"]
    lines = [
        f"{s['id']} {s.get('cron')} {s.get('timezone', '')}"
        f"{' (paused)' if s.get('paused') else ''}: "
        f"{(s.get('metadata') or {}).get('playbook', s.get('prompt', ''))}"
        for s in items
    ]
    return "\n".join(lines) or "No schedules."


@tool
async def cancel_playbook_schedule(schedule_id: str, runtime: ManagedDeepAgentRuntime) -> str:
    """Stop one of this person's playbook schedules."""
    try:
        await runtime.schedules.delete(schedule_id, owner=_owner(runtime))
    except ScheduleNotFoundError:
        return f"No schedule {schedule_id} of yours."
    return f"Cancelled {schedule_id}."


SCHEDULE_TOOLS = [schedule_playbook, list_playbook_schedules, cancel_playbook_schedule]
