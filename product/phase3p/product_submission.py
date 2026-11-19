"""Keep one browser submission alive across Streamlit script and fragment reruns."""
from dataclasses import dataclass, field
from threading import Event, Lock, Thread
from uuid import uuid4


@dataclass
class Submission:
    id: str
    question: str
    source_id: str | None
    cancelled: Event = field(default_factory=Event)
    launched: bool = False
    done: bool = False
    refresh_requested: bool = False
    result: object = None
    error: Exception | None = None


class Submissions:
    def __init__(self):
        self._lock = Lock()
        self._generation = 0
        self._activation = 0
        self._active = None

    def generation(self):
        with self._lock:
            return self._generation

    def activation_generation(self):
        with self._lock:
            return self._activation

    def accept_activation(self, generation):
        with self._lock:
            if self._active is not None or self._activation != generation:
                return False
            self._activation += 1
            return True

    def accept(self, generation, question, source_id=None):
        with self._lock:
            if generation != self._generation or self._active is not None:
                return False
            self._generation += 1
            self._active = Submission(uuid4().hex, question, source_id)
            return True

    def current(self):
        with self._lock:
            return self._active

    def launch(self, job, analyse, *args):
        with self._lock:
            if self._active is not job or job.launched or job.done:
                return
            job.launched = True
            if not job.question.strip():
                job.done = True
                return
            # A Streamlit rerun can retire its script thread. This worker owns no Streamlit state.
            try:
                Thread(target=self._work, args=(job, analyse, args), daemon=True).start()
            except Exception as exc:
                job.error = exc
                job.done = True

    def _work(self, job, analyse, args):
        result = error = None
        try:
            if not job.cancelled.is_set():
                result = analyse(job, *args)
        except Exception as exc:
            error = exc
        finally:
            with self._lock:
                job.result = result
                job.error = error
                job.done = True

    def cancel(self, *, invalidate=False, job=None):
        with self._lock:
            if invalidate:
                self._generation += 1
            if job is not None and job is not self._active:
                return
            job = self._active
            if job is not None and (invalidate or not job.done):
                job.cancelled.set()
                if not job.launched:
                    job.done = True

    def acknowledge(self, job):
        with self._lock:
            if self._active is job and job.done:
                self._active = None

    def request_refresh(self, job):
        with self._lock:
            if self._active is not job or not job.done or job.refresh_requested:
                return False
            job.refresh_requested = True
            return True
