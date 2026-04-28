# Awesome Quotes CLI

A simple command-line tool to fetch and display random inspirational quotes from the [Quotable API](https://quotable.io/).

## Features

- Fetch one or more random quotes with a single command
- Simple and lightweight
- No API key required

## Installation

### From PyPI (if published)
```bash
pip install awesome-quotes-cli
```

### From Source
1. Clone the repository:
```bash
git clone https://github.com/yourusername/awesome-quotes.git
```
2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

To get a single random quote:
```bash
quote_cli
```

To get multiple quotes (e.g., 3):
```bash
quote_cli -n 3
```

## Example Output

```
"The only way to do great work is to love what you do." — Steve Jobs

"Innovation distinguishes between a leader and a follower." — Steve Jobs

"Stay hungry, stay foolish." — Steve Jobs
```

## Requirements

- Python 3.6+
- requests library

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Quotable API](https://quotable.io/) for providing the quotes.