import time

from contextlib import asynccontextmanager
from typing import Any, Dict, List, Optional, Union, Tuple, Callable

from fastapi import FastAPI, HTTPException, BackgroundTasks, Response


from src.logs import setup_logging, get_logger
from src.app.app_state import AppState


setup_logging("app")
logger = get_logger(__name__)





state = AppState()



@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for FastAPI application.
    Initializes shared resources before the app starts and cleans up after it shuts down.
    """
    try:
        # Initialize resources (e.g., load models, set up database connections)
        logger.info("Initializing application resources...")
        
        # Simulate model loading
        time.sleep(2)  # Replace with actual model loading code
        state.model = "Loaded ML Model"  # Placeholder for the loaded model
        
        logger.info("Application resources initialized.")
        
        yield  # Control is passed to the application here
        
        # Clean up resources (e.g., close database connections)
        logger.info("Cleaning up application resources...")
        
        # Simulate cleanup
        time.sleep(1)  # Replace with actual cleanup code
        state.model = None  # Clear the model from memory
        
        logger.info("Application resources cleaned up.")
    except Exception as e:
        logger.error(f"Error during application lifespan: {e}")
        raise
    finally:
        logger.info("Application lifespan context has ended.")