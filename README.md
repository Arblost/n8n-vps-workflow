# n8n VPS Workflow Automation

VPS-compatible workflow automation application built with FastAPI and Python. This project replicates n8n-style workflow functionality with a focus on simplicity and VPS deployment.

## Features

- ✅ **REST API** - FastAPI backend with CORS support
- ✅ **Workflow Engine** - Execute multi-step workflows with various action types
- ✅ **Web Dashboard** - Simple interface to manage and monitor workflows
- ✅ **VPS Compatible** - Designed for easy deployment on any VPS provider
- ✅ **Background Execution** - Asynchronous workflow processing

## Project Structure

```
n8n-vps-workflow/
├── main.py              # FastAPI application entry point
├── workflow_engine.py   # Workflow execution engine
├── requirements.txt     # Python dependencies
├── static/             # Frontend files
│   ├── index.html      # Web dashboard
│   ├── app.js          # Frontend logic
│   └── style.css       # Styling
└── .gitignore          # Git ignore rules
```

## Installation

### Prerequisites

- Python 3.8+
- pip

### Setup

1. Clone the repository:
```bash
git clone https://github.com/Arblost/n8n-vps-workflow.git
cd n8n-vps-workflow
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python main.py
```

4. Access the dashboard:
```
http://localhost:8000
```

## API Endpoints

### Get All Workflows
```
GET /api/workflows
```

### Execute Workflow
```
POST /api/workflows/{workflow_id}/execute
```

### Get Executions
```
GET /api/executions
```

## Workflow Types

The engine supports multiple step types:

- **log** - Log messages
- **delay** - Wait for specified seconds
- **http_request** - Make HTTP requests

## VPS Deployment

### Option 1: FastMCP Cloud (Recommended - FREE)

1. Visit [gofastmcp.com](https://gofastmcp.com/getting-started/welcome)
2. Sign up for free beta access
3. Deploy your Python application
4. Follow their deployment guide

### Option 2: Manual VPS Deployment

1. Choose a VPS provider (DigitalOcean, AWS, Linode, etc.)
2. Set up a server with Python 3.8+
3. Clone and install the application
4. Use a process manager like `systemd` or `supervisor`
5. Configure nginx as a reverse proxy

## Technologies Used

- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation
- **Vanilla JS** - Frontend (no framework dependencies)

## Development

This project was created using **Antigravity AI** to replicate n8n workflow functionality with VPS compatibility in mind.

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue on GitHub.

---

**Repository**: https://github.com/Arblost/n8n-vps-workflow
