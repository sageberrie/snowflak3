# Snowflak3

A simple Python utility that retrieves information about a Discord account using its User ID.

## Features

* Username lookup
* Display name lookup
* User ID display
* Account creation date
* Account age calculation

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/sageberrie/snowflak3.git
cd snowflak3
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

#### Windows

```powershell
.venv\Scripts\activate
```

#### Linux / macOS

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration

Set your Discord bot token as an environment variable.

### Windows (PowerShell)

```powershell
$env:DISCORD_TOKEN="YOUR_BOT_TOKEN"
```

### Windows (Command Prompt)

```cmd
set DISCORD_TOKEN=YOUR_BOT_TOKEN
```

### Linux / macOS

```bash
export DISCORD_TOKEN="YOUR_BOT_TOKEN"
```

## Usage

Run the program:

```bash
python snowflak3.py
```

Enter a Discord User ID when prompted.

## Example Output

```text
Discord User ID: 80351110224678912

Discord Account Information
----------------------------------------
Username     : ExampleUsername
Display Name : ExampleUser
User ID      : 80351110224678912
Created      : 2015-01-23 01:51:16 UTC
Age (days)   : 4176
----------------------------------------
```

## Requirements

* Python 3.10+
* discord.py

## License

MIT License
