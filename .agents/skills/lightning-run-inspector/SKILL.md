---
name: lightning-run-inspector
description: Inspect, monitor, and profile active Lightning AI workloads, running studios, headless jobs, hardware telemetry (CPU, GPU, RAM, VRAM), and training run progress.
---

# Lightning AI Run Inspector & Telemetry

A structured, LLM-agnostic workflow to discover, inspect, and evaluate active workloads, training runs, and hardware performance across Lightning AI teamspaces and persistent Studios.

## Core Workflow

```
1. Auth & Membership Discovery
       │
       ▼
2. Owner Slug Resolution (Org vs User)
       │
       ▼
3. Workload Discovery (Studios, Jobs, MMT)
       │
       ▼
4. Hardware & Telemetry Inspection (CPU, GPU, RAM, VRAM)
       │
       ▼
5. Training Run & Log Progress Tracking (Tails, Epoch Transitions)
       │
       ▼
6. Deep Evaluation & Convergence Diagnostics (AdamW vs SAM, Loss, Acc/F1)
```

---

## 1. Authentication & Membership Discovery

Find all accessible teamspaces and projects associated with the account.

### CLI (`uvx lightning-sdk` or `lightning`)
```bash
# If lightning CLI is not in PATH, use: uvx lightning-sdk
uvx lightning-sdk api /v1/memberships | jq -r '.memberships[] | [.projectId, .name, .ownerType, .ownerId] | @tsv'
```

### Python SDK / Script
```python
import subprocess, json

def lightning_api(endpoint: str) -> dict:
    cmd = ["uvx", "lightning-sdk", "api", endpoint]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"API call failed: {res.stderr}")
    return json.loads(res.stdout)

memberships = lightning_api("/v1/memberships").get("memberships", [])
for m in memberships:
    print(f"Project: {m.get('name')} | ID: {m.get('projectId')} | OwnerType: {m.get('ownerType')} | OwnerID: {m.get('ownerId')}")
```

---

## 2. Owner Slug Resolution

Lightning SDK and CLI commands require the **slug/name** of the owner (not the internal UUID/ID) when specifying teamspaces (e.g. `--teamspace <owner-slug>/<teamspace-name>` or `Teamspace(name, org="<org-slug>")`).

### Resolution Command
```bash
# Given an organization ownerId (e.g. from membership)
OWNER_ID="<ownerId>"
OWNER_SLUG=$(uvx lightning-sdk api "/v1/orgs/${OWNER_ID}" | jq -r .name)
echo "Owner Slug: $OWNER_SLUG"
```

---

## 3. Workload Discovery Across Projects

Scan all discovered projects for running Studios (`cloudspaces`), standalone batch Jobs, or Multi-Machine Training (`MMT`).

### Discovery Script
```python
# List studios and jobs per project
for m in memberships:
    pid = m.get("projectId")
    pname = m.get("name")
    
    # 1. Check Studios (Cloudspaces)
    studios = lightning_api(f"/v1/projects/{pid}/cloudspaces").get("cloudspaces", [])
    for cs in studios:
        status = cs.get("status", {})
        code_status = cs.get("codeStatus", {}).get("inUse", {})
        phase = code_status.get("phase", status.get("phase", "STOPPED"))
        machine = code_status.get("computeConfig", {}).get("name", "none")
        print(f"[Studio] Name: {cs.get('name')} | ID: {cs.get('id')} | State: {phase} | Machine: {machine}")

    # 2. Check Standalone Jobs
    jobs = lightning_api(f"/v1/projects/{pid}/jobs").get("jobs", [])
    for j in jobs:
        j_phase = j.get("status", {}).get("phase", "UNKNOWN")
        j_machine = j.get("spec", {}).get("machineType", "unknown")
        print(f"[Job] Name: {j.get('name')} | State: {j_phase} | Machine: {j_machine}")
```

---

## 4. Hardware Telemetry & Remote Inspection

For running Studios, attach to compute via `lightning_sdk.Studio` to query GPU, CPU, RAM, VRAM, and active processes without interrupting execution.

### Telemetry Execution Recipe

```python
from lightning_sdk import Studio, Teamspace

# Initialize Studio instance
ts = Teamspace("<teamspace-name>", org="<owner-slug>")  # or user="<username>"
studio = Studio("<studio-name>", teamspace=ts)

telemetry_command = """
echo "=== CPU & LOAD AVERAGE ==="
lscpu | grep -E 'Model name|Socket|Thread|NUMA|CPU\(s\):'
uptime
top -bn1 | head -n 25

echo "=== RAM MEMORY ==="
free -h
vmstat 1 3

echo "=== GPU METRICS ==="
nvidia-smi --query-gpu=name,driver_version,utilization.gpu,utilization.memory,memory.total,memory.used,memory.free,temperature.gpu,power.draw,power.limit,clocks.current.graphics,clocks.current.memory --format=csv

echo "=== ACTIVE GPU PROCESSES ==="
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv

echo "=== DISK I/O & STORAGE ==="
df -h /teamspace
"""

out, exit_code = studio.run_with_exit_code(telemetry_command)
print(out)
```

---

## 5. Training Runs & Progress Inspection

Identify running models, hyperparameters, loss trends, throughput, and estimated time to completion (ETA).

### Run Directory & Process Inspection
```python
run_inspection_cmd = """
echo "=== ACTIVE TRAINING PROCESSES ==="
ps -ef | grep -E 'python.*(train|main|run)' | grep -v grep

echo "=== RECENT RUN DIRECTORIES ==="
ls -lat /teamspace/studios/this_studio/runs/ 2>/dev/null || ls -lat ~/runs/

echo "=== RUN METADATA & PARAMETERS ==="
for meta in $(find /teamspace/studios/this_studio/runs -name "run-metadata.json" -maxdepth 3 2>/dev/null); do
  echo "--- File: $meta ---"
  cat "$meta"
  echo ""
done

echo "=== LATEST 30 LINES OF TRAIN LOGS ==="
for log in $(find /teamspace/studios/this_studio/runs -name "*train*.log" -maxdepth 3 2>/dev/null); do
  echo "--- Log: $log ---"
  tail -n 30 "$log"
  echo ""
done

echo "=== VALIDATION TRANSITION POINTS ==="
for log in $(find /teamspace/studios/this_studio/runs -name "*train*.log" -maxdepth 3 2>/dev/null); do
  echo "--- Validation steps in: $log ---"
  grep -C 3 '\[Val\]' "$log" | tail -n 30
  echo ""
done
"""

out, exit_code = studio.run_with_exit_code(run_inspection_cmd)
print(out)
```

---

## 6. Training Evaluation & Convergence Diagnostics

When evaluating the result of active runs from `train.log` tails and validation checkpoints, follow this analytical framework:

### A. Epoch-by-Epoch Metric Extraction
Extract and construct a progression table for each active run:
- **Train Loss**: Measures batch loss reduction on augmented training batches.
- **Val Loss**: Unaugmented evaluation loss on the validation/selection split.
- **Val Accuracy / Macro F1**: Decision classification metric.
- **Throughput (`img/s`)**: Rate of sample processing.
- **Cadence (Time per Epoch)**: Actual elapsed wall time vs ETA.

### B. Optimizer & Regime Diagnostics

| Optimizer / Method | Expected Throughput | Typical Warmup Dynamics | Convergence Pattern |
| :--- | :--- | :--- | :--- |
| **AdamW / Standard SGD** | Baseline ($1.0\times$) | Fast, monotonic drop in loss; early rapid ramp in accuracy. | Quick initial progress; prone to narrow local minima if over-parameterized. |
| **SAM / ASAM** | $\approx 0.45\times - 0.50\times$ (2 passes/step) | Slower early accuracy ramp; loss may oscillate as perturbations probe sharpness. | Flatter minima, superior out-of-distribution real-world generalization post-warmup. |

### C. Standard Evaluation Reporting Format

Structure user-facing evaluations as follows:

```markdown
### 📊 [Run ID] ([Profile Name] - [Optimizer])
* **Progresso:** Época X/Y (~Z% concluída)
* **Taxa de Throughput:** ~N img/s (~M min/época)
* **Trecho final do log:** (últimas linhas relevantes)

#### Trajetória de Validação:
| Época | Train Loss | Val Loss | Val Acc / F1 | Observação |
| :---: | :---: | :---: | :---: | :--- |
| 1 | ... | ... | ... | Warmup inicial |
| 2 | ... | ... | ... | ... |

* **Diagnóstico:**
  - Análise de estabilidade do gradiente e monotonicidade da perda.
  - Avaliação da fase do scheduler (warmup vs plateau vs cosine decay).
  - Identificação precoce de overfitting ou subotimização.
```

---

## 7. Common Pitfalls & Edge Cases

| Issue / Symptom | Root Cause | Resolution |
| :--- | :--- | :--- |
| `Organization '<id>' does not exist` | SDK was passed the org ID instead of org slug/name. | Resolve slug first via `api /v1/orgs/<id>` and use the `.name` attribute. |
| `command not found: lightning` | CLI not in global environment. | Use `uvx lightning-sdk` or `uv run --with lightning-sdk python ...`. |
| `500 EOF / session busy` | Ephemeral connection glitch when submitting studio command. | Implement retry logic with a short `time.sleep(2)` backoff. |
| Empty `/v1/projects/<pid>/jobs` | Treinos executados interativamente dentro de Studios não aparecem como jobs headless. | Inspecione os processos do Studio ativo usando `ps -ef` e `nvidia-smi`. |
| `SyntaxWarning: invalid escape sequence` | Regex em scripts python sem raw string `r'...'` para colchetes `\[Val\]`. | Use raw string `r'\[Val\]'` ou script shell puro. |
