<div align="center">

<img src="assets/logo.svg" alt="Scopora logo" width="180" />

# Scopora

**Agents you can watch at work.**

[Documentation](docs/index.md) | [Roadmap](docs/roadmap.md) | [Examples](examples/) | [Contributing](CONTRIBUTING.md)

[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![Version](https://img.shields.io/badge/version-v0.1.0-brightgreen.svg)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-MIT-black.svg)](LICENSE)
[![CI](https://github.com/scopora-ai/scopora/actions/workflows/ci.yml/badge.svg)](https://github.com/scopora-ai/scopora/actions/workflows/ci.yml)

</div>

## What is Scopora?

Scopora is a lightweight, production-minded framework for building AI agents
with clear abstractions: a reasoning loop, tools, memory, permissions and
observable task execution — without locking you into one model provider.


<div align="center">
  <img src="assets/architecture.svg" alt="Scopora architecture" width="900" />
</div>

## News

- **[2026-12] `FEAT`** : Task planning with live progress tracking.
- **[2026-12] `FEAT`** : Tool registry with permission checks before execution.
- **[2026-12] `INTE`** : Model-provider interface — bring your own LLM API key.

## Community

- X / Twitter: [@AgentScopeBase](https://x.com/AgentScopeBase)
- Discord: coming soon
- Website: https://scopora-ai.github.io/scopora/

## Quickstart

### Installation

> Scopora requires **Python 3.11** or higher.

From source:

```bash
git clone https://github.com/scopora-ai/scopora.git
cd scopora
pip install -e .
```

### Your first agent

```python
from scopora import Agent, Toolkit

agent = Agent(
    name="Friday",
    system_prompt="You're a helpful assistant.",
    toolkit=Toolkit(),
)

plan = agent.plan("Research a topic and write a summary")
for step in plan:
    print(step.status, step.title)
```

Run the bundled example:

```bash
python examples/quickstart.py
```

## Agent

The SDK layer — compose an agent from a small set of building blocks:

| Building block | What's inside |
| --- | --- |
| **ReAct loop** | Reasoning-acting loop with structured output and tool calling |
| **Toolkit** | Register Python functions as tools, with permission checks |
| **Model** | Provider interface for LLM, embedding and TTS models |
| **Memory** | Session memory with switchable backends |
| **Task planning** | Breaks complex work into a tracked plan and updates it live |
| **Event system** | Streams reasoning, tool calls and results to any frontend |
| **Permissions** | Confirmation, bypass mode, and fine-grained tool control |
| **Workspace** | Isolated tool and code execution |

<div align="center">
  <img src="assets/images/task.gif" alt="Task planning demo" width="860" />
  <br />
  <em><strong>Task planning</strong> — the agent breaks complex work into a tracked plan and updates it as it goes.</em>
</div>

## Agent Service

Ship your agent as an app: a backend service plus a web UI, with sessions,
scheduling and background tasks out of the box. See
[`examples/agent_service/`](examples/agent_service/).

| Capability | What you get |
| --- | --- |
| **Serving** | Multi-session isolation, HTTP API, pre-built Web UI |
| **Agent team** | Leader-worker orchestration and built-in team tools |
| **Channels** | Connect agents to Discord, Telegram, or custom channels |
| **Scheduling** | Scheduled tasks, agent wakeup, background offloading |
| **Persistence** | Agent state and sessions stored between runs |

## Repository layout

```text
.
├── assets/            # Logo, architecture diagram, demo GIFs
├── docs/              # Documentation and roadmap
├── examples/          # Runnable examples
├── src/scopora/    # The SDK
├── tests/             # Test suite
├── CONTRIBUTING.md
├── CHANGELOG.md
└── LICENSE
```

## Contributing

We welcome contributions from the community. Please read
[CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## Contributors

Thanks to everyone who has contributed to Scopora.

<a href="https://github.com/scopora-ai/scopora/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=scopora-ai/scopora" alt="Scopora contributors" />
</a>

## License

Scopora is released under the MIT License. See [LICENSE](LICENSE).
