import uuid
import time
from typing import Dict, Any, Optional

class JobManager:
    """In-memory job tracker for asynchronous background processing."""
    
    def __init__(self):
        self._jobs: Dict[str, Dict[str, Any]] = {}
        
    def create_job(self, job_type: str, user_id: Optional[str] = None) -> str:
        job_id = f"job-{uuid.uuid4().hex[:12]}"
        now = time.time()
        self._jobs[job_id] = {
            "job_id": job_id,
            "job_type": job_type,
            "user_id": user_id,
            "status": "queued", # queued, processing, completed, failed
            "progress": 0,
            "result": None,
            "error": None,
            "created_at": now,
            "updated_at": now,
        }
        return job_id

    def update_job(self, job_id: str, status: str, progress: int = 0, result: Any = None, error: Optional[str] = None):
        if job_id in self._jobs:
            self._jobs[job_id]["status"] = status
            self._jobs[job_id]["progress"] = progress
            self._jobs[job_id]["updated_at"] = time.time()
            if result is not None:
                self._jobs[job_id]["result"] = result
            if error is not None:
                self._jobs[job_id]["error"] = error

    def get_job(self, job_id: str) -> Optional[Dict[str, Any]]:
        return self._jobs.get(job_id)

job_manager = JobManager()
