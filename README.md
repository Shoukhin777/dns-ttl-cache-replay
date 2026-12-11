# DNS TTL Cache Replay

Created and owned by Shoukhin.

Replay DNS cache decisions over synthetic lookup events to study TTL expiry and stale answer windows.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "events": [
    {
      "at": 0,
      "name": "service.test",
      "answer": "target-a",
      "ttl": 60
    },
    {
      "at": 30,
      "name": "service.test",
      "answer": "target-b",
      "ttl": 60
    },
    {
      "at": 60,
      "name": "service.test",
      "answer": "target-b",
      "ttl": 60
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the calculation completed, not that real infrastructure is safe. Invalid input exits 2.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Ordered lookup events with nondecreasing integer timestamps, normalized synthetic name and candidate authoritative answer plus TTL. |
| Output | Per-query cache hit or miss, selected answer, expiry time, authoritative-answer mismatch and summary counts. |
| Limitations | Single cache model, fixed authoritative observations supplied by caller; no real DNS requests, resolver behavior, negative-cache SOA rules, prefetch, eviction or DNSSEC. A mismatch is not evidence of an actual outage. |

Use synthetic or authorized inputs; review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Dns #Ttl #Cache #Simulation #Networking #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
