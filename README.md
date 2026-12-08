# Open SME AI Automation

Early-stage Python toolkit for small manufacturing and trading businesses. Version 0.1.0.

## Features
- GST-inclusive quotation totals from tax-exclusive prices, with percentage discounts.
- Manufacturing cost per unit and low-stock checks.
- Read-only Zoho Books invoices, contacts and items, and Zoho CRM leads and deals, one page per call.
- Local MCP server over standard input/output.

## Installation
Requires Python 3.10 or newer. Clone the repository, open its directory, then run:

```sh
python -m venv .venv
# Activate the virtual environment for your operating system
python -m pip install -r requirements.txt
python -m unittest -v
python server.py
```

For an MCP client, configure a local stdio server with the absolute path to the virtual environment's Python executable as command and the absolute path to server.py as its sole argument. The server waits for MCP protocol messages, not interactive keyboard commands.

## Zoho configuration
Set environment variables in your local environment or MCP client configuration (never commit real values):

- ZOHO_REGION: defaults to in; use your account's data centre.
- ZOHO_BOOKS_TOKEN: OAuth access token with read-only invoice, contact and item permissions.
- ZOHO_CRM_TOKEN: OAuth access token with read-only lead and deal permissions.
- ZOHO_ORGANIZATION_ID: your Books organization ID.

Obtain tokens using Zoho's OAuth documentation. Tokens expire; this prototype does not refresh them automatically. The calculation tools work without credentials. Live API compatibility must be verified with your account. API responses can contain confidential data; only connect trusted clients and authorized accounts.

## Example
```python
from business import quotation
print(quotation(4, 3400, gst_percent=18))
```

Expected total: 16048.00. Tax rates are supplied by the caller; this is not a statutory invoice or tax compliance engine.

## Roadmap
OAuth refresh, pagination helpers, n8n examples, WhatsApp integration, automated integration tests and improved documentation. These are planned, not implemented.

## Contributions
Report reproducible issues or propose improvements through GitHub. Use synthetic data in examples and tests. Never publish credentials or customer records. This is an experimental starter, not production-ready software.

## License
MIT (see the repository LICENSE file).
