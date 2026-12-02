# GET /api/v1/edition

Edition of this server and the features its extensions provide. Clients use it to show or
hide features, instead of guessing from a subscription. No authentication required, so
clients can read it before signing in.

| | |
| --- | --- |
| Auth | None |
| Workspace header | Not used |
| Role | — |
| Success | `200 OK` |

The open-source server alone always answers `community` with no features. Subscriber-only
features ship in separate extension packages, as described in
[ADR 0001](../design/0001-edition-boundary.md); the server does not load extensions yet.

## Request model

No body, path parameters, or query parameters.

## Response model

| Field | Type | Description |
| --- | --- | --- |
| `edition` | `string` | `"community"` for the open-source server alone, else the edition named by the installed extensions |
| `features` | `string[]` | Identifiers of the features that installed extensions provide; empty in the community edition |

## Example

```bash
curl -s http://localhost:8000/api/v1/edition
```

```json
{
  "edition": "community",
  "features": []
}
```
