# LoadLink

**Work-in-progress prototype — no live users.**

LoadLink is a small Python prototype that extracts a few structured fields from a sample freight load-tender email: origin, destination, weight, and pickup date.

The prototype was extracted from research work at Hwy Haul, an unpaid role. It is not a deployed Hwy Haul product, has no live users, and does not claim adoption, operational use, commercial validation, or partnerships. The parser handles only a simple illustrative format and requires substantial validation, security review, and domain expertise before any production use.

## Quick start

```bash
python -c "from loadlink.parser import parse_load_tender; print(parse_load_tender('Origin: San Jose, CA\nDestination: Phoenix, AZ\nWeight: 18,500 lbs\nPickup Date: 2026-08-17'))"
```

## Development

```bash
python -m pytest
```

## Status

This is an early prototype for learning and discussion. Contributions and feedback are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

## Research references

See [docs/paper_references.md](docs/paper_references.md) for two ACM SIGCSE 2026 papers associated with the author's broader research context.

## License

MIT. See [LICENSE](LICENSE).
