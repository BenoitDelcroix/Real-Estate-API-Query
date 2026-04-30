# Real-Estate-API-Query

Simple Python script to query RealtyAPI's Zillow map-bounds endpoint and save the API response to a local JSON file.

## What this project does

- Sends a GET request to `https://zillow.realtyapi.io/search/bymapbounds`.
- Uses query parameters defined in [main.py](main.py).
- Reads your API key from the `REALTY_API_KEY` environment variable.
- Writes the response payload to [response.json](response.json) in the project root.

## Project structure

- [main.py](main.py): Main script containing request URL, params, headers, and file export logic.
- [pyproject.toml](pyproject.toml): Python metadata and dependencies.
- [README.md](README.md): Project documentation.

## Requirements

- Python 3.11+
- A valid RealtyAPI key

Dependencies (from [pyproject.toml](pyproject.toml)):

- requests
- dotenv

## Setup

1. Clone the repository and move into it.
2. Create and activate a virtual environment (optional but recommended).
3. Install dependencies with your preferred tool.
4. Create a `.env` file in the project root.

Example `.env`:

```env
REALTY_API_KEY=your_api_key_here
```

## Run

If you use uv:

```bash
uv run main.py
```

If you use pip + venv:

```bash
python main.py
```

After execution, the script creates or overwrites [response.json](response.json).

## Configuration

You can modify search parameters directly in [main.py](main.py), including:

- Map bounds (`eastLongitude`, `westLongitude`, `northLatitude`, `southLatitude`)
- Page and sort options
- Listing filters (status, bedrooms, bathrooms, home type, etc.)

## Notes and troubleshooting

- If `REALTY_API_KEY` is missing or invalid, the API request may fail.
- If the API returns non-JSON or an error page, `response.json` writing may fail.
- Start with minimal filters if your request is rejected, then add filters incrementally.

## License

See [LICENSE](LICENSE).
