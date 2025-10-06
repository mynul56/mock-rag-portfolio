"""
Production server configuration for running the FastAPI app with the appropriate server based on the platform.
For Windows: Uses Waitress
For Unix: Uses Gunicorn (when installed)
"""

import os
import sys
from pathlib import Path
from loguru import logger

# Add project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)

# Configure logging for production
log_path = Path(project_root) / "logs"
log_path.mkdir(exist_ok=True)

logger.remove()  # Remove default handler
logger.add(
    log_path / "production.log",
    rotation="500 MB",
    retention="10 days",
    compression="zip",
    level="INFO"
)

# Import the FastAPI app
from src.app import app

def run_server():
    """
    Run the appropriate production server based on the platform
    """
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    
    if sys.platform == "win32":
        logger.info("Starting Waitress server on Windows")
        from waitress import serve
        serve(app, host=host, port=port)
    else:
        try:
            logger.info("Starting Gunicorn server on Unix")
            import gunicorn.app.base
            
            class StandaloneApplication(gunicorn.app.base.BaseApplication):
                def __init__(self, app, options=None):
                    self.options = options or {}
                    self.application = app
                    super().__init__()

                def load_config(self):
                    for key, value in self.options.items():
                        self.cfg.set(key.lower(), value)

                def load(self):
                    return self.application
            
            options = {
                "bind": f"{host}:{port}",
                "workers": os.getenv("WORKERS", "4"),
                "worker_class": "uvicorn.workers.UvicornWorker",
                "accesslog": str(log_path / "access.log"),
                "errorlog": str(log_path / "error.log"),
                "capture_output": True,
                "loglevel": "info"
            }
            
            StandaloneApplication(app, options).run()
            
        except ImportError:
            logger.error("Gunicorn not installed. Please install it using: pip install gunicorn")
            sys.exit(1)

if __name__ == "__main__":
    run_server()