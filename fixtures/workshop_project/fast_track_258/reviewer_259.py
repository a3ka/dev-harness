"""Миграция только ревью-ноги И5: R-1060 п.1, контракт 259."""
import importlib.util
from pathlib import Path

path = Path(__file__).resolve().parent.parent / 'fast_done_reviewer_259/adapter.py'
spec = importlib.util.spec_from_file_location('adapter259', path)
adapter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adapter)
review = adapter.review
attach = adapter.attach258
migrated_norm = adapter.migrated_norm
select_shard = adapter.select_shard
run_workers = adapter.run_workers
