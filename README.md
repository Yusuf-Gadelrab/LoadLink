# LoadLink

Prototype Python parser that extracts a small set of structured fields from freight load-tender emails.

**Attribution: this prototype came out of research work done for Hwy Haul (unpaid role). It is not a personal product and it is not a deployed Hwy Haul product.**

**Status: illustrative prototype. No users, no deployments, no adoption or commercial validation claimed.**

## What it does

`parse_load_tender()` takes the raw text of a load-tender email and returns a dictionary with four fields:

- `origin` — pickup location string
- `destination` — delivery location string
- `weight_lbs` — integer pounds, parsed from a line such as `Weight: 18,500 lbs`
- `pickup_date` — pickup date string, returned as written

Matching is line-based and case-insensitive against labeled lines (`Origin:`, `Destination:`, `Weight:`, `Pickup Date:`). Fields that are missing or in an unfamiliar format are returned as `None` rather than inferred.

## Tech stack

- Python 3.10+ (PEP 604 `X | None` type syntax)
- Standard library only (`re`) — no runtime dependencies
- `pytest` for tests

## How to run

```bash
git clone https://github.com/Yusuf-Gadelrab/LoadLink.git
cd LoadLink
```

Parse a sample tender:

```bash
python -c "from loadlink.parser import parse_load_tender; print(parse_load_tender('Origin: San Jose, CA\nDestination: Phoenix, AZ\nWeight: 18,500 lbs\nPickup Date: 2026-08-17'))"
```

Run the tests:

```bash
python -m pytest
```

## Scope and limitations

The parser recognizes one simple labeled format. Real tender emails vary widely in structure, and this code would need substantial validation, security review, and domain expertise before any operational use.

## Related

- [Author's research reference](docs/paper_references.md)
- [Contributing](CONTRIBUTING.md)

## License

MIT. See [LICENSE](LICENSE).
