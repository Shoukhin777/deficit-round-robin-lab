# deficit-round-robin-lab

Created and owned by Shoukhin.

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
