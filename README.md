# Kuma Bulk Update Tools

Automated scripts for managing Uptime Kuma monitors in bulk. Create and manage multiple branch location monitors with a single command.

## Features

- **Test.py**: Bulk create monitors for multiple locations using SocketIO connection
- **Test2.py**: Interactive monitor creation with status tracking

## Setup

### 1. Clone Repository
```bash
git clone https://github.com/your-username/kuma-bulk-update.git
cd kuma-bulk-update
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install python-socketio python-engineio
```

### 4. Configure Credentials
```bash
cp .env.example .env
```
Edit `.env` with your Kuma server details:
```env
KUMA_URL=http://your-kuma-server:3001
KUMA_USER=your_username
KUMA_PASS=your_password
```

### 5. Update Branch Configuration
Edit the `BRANCHES` list in `Test.py` or `Test2.py` with your actual locations:
```python
BRANCHES = [
    ("Branch Name", "branch_code", "192.168.1.1"),
    ("Another Branch", "branch_code_2", "192.168.1.2"),
]
```

## Usage

### Run Bulk Monitor Creation (Test.py)
```bash
python Test.py
```

### Run Interactive Monitor Creator (Test2.py)
```bash
python Test2.py
```

## Configuration

Both scripts support the following configuration options:

- `KUMA_URL`: Your Uptime Kuma server URL
- `KUMA_USER`: Kuma login username
- `KUMA_PASS`: Kuma login password
- `INTERVAL`: Ping interval in seconds (default: 60)
- `MAX_RETRIES`: Max retries before marking down (default: 3)
- `RETRY_INTERVAL`: Retry interval in seconds (default: 60)

## Security

**Important**: Never commit credentials to version control!

- Use `.env` file for storing sensitive credentials
- `.env` is listed in `.gitignore` to prevent accidental commits
- Always use `.env.example` as a template

## Troubleshooting

### Connection Failed
- Verify Kuma server is running and accessible
- Check `KUMA_URL` in `.env`

### Login Failed
- Verify username and password in `.env`
- Ensure user has appropriate permissions in Kuma

### Monitors Not Created
- Check branch IP addresses are valid
- Verify network connectivity to branch IPs
- Review output logs for specific errors

## License

MIT

## Support

For issues and questions, please open an issue on GitHub.
