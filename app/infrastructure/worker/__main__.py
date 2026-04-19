"""ARQ worker entry point — python -m app.infrastructure.worker"""

from arq.worker import run_worker

from app.infrastructure.worker.tasks import WorkerSettings


def main():
    """Start the ARQ worker process."""
    run_worker(WorkerSettings)


if __name__ == "__main__":
    main()
