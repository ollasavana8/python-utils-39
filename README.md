# python-utils-39

A collection of lightweight, high-performance utility functions designed to streamline daily Python development tasks. This library focuses on reducing boilerplate code for string manipulation, file I/O, and asynchronous task management.

## Features

*   **Robust File Handling:** Simplified context managers for recursive directory traversal and automatic file encoding detection.
*   **Performance Decorators:** Built-in caching, timeout, and execution time monitoring decorators to optimize function bottlenecks.
*   **Extended String Utilities:** Advanced regex-based parsers for clean data extraction and intuitive string formatting helpers.
*   **Async Helpers:** Thread-safe task queuing and non-blocking retry mechanisms for network-bound operations.

## Installation

Install the package directly via pip:

```bash
pip install python-utils-39
```

Or add it to your `requirements.txt`:

```text
python-utils-39>=1.0.0
```

## Basic Usage

Quickly leverage the utility module to handle common tasks with minimal syntax:

```python
from pyutils39 import files, decorators

# Measure execution time of a function
@decorators.time_execution
def process_data(path):
    # Safely read file content with encoding auto-detection
    data = files.read_smart(path)
    return data.strip()

# Run tasks
result = process_data('config.json')
print(f"Result processed successfully.")
```

## License

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---
*Developed by Developer. Built for Python 3.9+.*