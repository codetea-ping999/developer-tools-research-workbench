# Developer Tools Research Workbench

**Creative rendering, knowledge retrieval, remote operations, storage, and narrative writing are different jobs.**

[日本語](README.ja.md) · [Pinned catalog](docs/CATALOG.md) · [Isolated evaluation](docs/QA.md) · [Security](docs/SECURITY.md)

Five reviewed repositories are recorded at exact upstream commits and latest stable release tags. These are independent reference candidates, not a combined service or one anti-slop/design package. RAEA is the single candidate relevant to rendering/motion quality experiments; the other four belong to separate workflows. The companion UI Motion Quality Workbench is a separate planned kit for visual evidence and design review, not replaced or modified by this catalog.

| Domain | Tool | Research question |
|---|---|---|
| Creative | RAEA | Can an isolated renderer produce a correct frame sequence within budget? |
| Knowledge | RAGFlow | Can synthetic document retrieval return correct references without data leakage? |
| Remote operations | Motty | Can a disposable test environment enforce Observe / Ask and scope boundaries? |
| Storage | MangoDisk | Can a synthetic fixture explain disk usage and proposed actions without touching out-of-scope data? |
| Narrative | Pagekin | Can synthetic narrative maintain characters and chronology with isolated inference? |

```mermaid
flowchart LR
 A[Choose one need] --> B[Review pinned source and terms]
 B --> C[Isolated synthetic fixture]
 C --> D[Verify data boundary and actual quality]
 D --> E[Independent human adoption decision]
```

## Offline research CLI

Python 3.11+, standard library only. No upstream code or assets redistributed; no software installed, device scanned, SSH connection attempted, credential accessed, model called, service connected or media generated.

```sh
python3 workbench.py validate
python3 workbench.py sources
python3 workbench.py list --category creative
python3 workbench.py plan raea
python3 workbench.py plan ragflow
python3 workbench.py plan motty
python3 workbench.py plan mangodisk
python3 workbench.py plan pagekin
python3 -m unittest discover -s tests -v
```

Plans are pending validation only; installation or any live operation requires independent authorization. MIT applies to original workbench code/docs only. RAEA's current source uses FSL-1.1-ALv2 with competing-use restrictions, not a permissive open-source license; do not incorporate it into products without a legal review. Source/release metadata is not proof of runtime operation or binary integrity.
