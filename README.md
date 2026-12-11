# deficit-round-robin-lab

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Simulate weighted fair queue scheduling with deficit round robin and variable packet sizes.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Finite ordered packet queues, flow weights and base quantum |
| Output | Deterministic packet scheduling replay |
| Limits | No live packet I/O, arrivals, wall-clock timing or guaranteed bandwidth. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py queues.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Fairness #Networking #Python #Queueing #Scheduling #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Replay deficit round robin with weighted quanta and packet-sized work items in a bounded offline scheduler.

## Usage (Python 3.10+)

```sh
python tool.py queues.json
python -m unittest -v
```

Example JSON input:

```json
{
  "base_quantum": 100,
  "flows": [
    {
      "id": "a",
      "weight": 1,
      "packets": [
        90,
        90,
        90
      ]
    },
    {
      "id": "b",
      "weight": 2,
      "packets": [
        150,
        150,
        150
      ]
    }
  ]
}
```

Each flow starts with a zero deficit and an ordered queue of positive packet sizes. Active flows receive base_quantum × weight per round, send complete head packets while affordable, and discard unused credit when empty. Empty flows do not accumulate credit. The input flow order defines traversal. If a complete round sends nothing, the simulator advances to the next round at which at least one head packet becomes affordable, preserving the round number. No wall-clock timing, new arrivals, actual packet I/O or bandwidth guarantee is modeled. Inputs are synthetic; do not disclose actual packet traces.

## License
MIT. See LICENSE.
