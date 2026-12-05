import time
import tracemalloc
from collections.abc import Callable
from typing import TypeVar


Input = TypeVar("Input")


def run(
    part1: Callable[[Input], object],
    part2: Callable[[Input], object],
    input_data: Input,
) -> None:
    owns_memory_trace = not tracemalloc.is_tracing()
    if owns_memory_trace:
        tracemalloc.start()

    try:
        for label, part in (("Part 1", part1), ("Part 2", part2)):
            if owns_memory_trace:
                tracemalloc.reset_peak()

            wall_started = time.perf_counter()
            cpu_started = time.process_time()
            result = part(input_data)
            wall_elapsed = time.perf_counter() - wall_started
            cpu_elapsed = time.process_time() - cpu_started
            wall_ms = wall_elapsed * 1_000
            cpu_ms = cpu_elapsed * 1_000

            if owns_memory_trace:
                _, peak_bytes = tracemalloc.get_traced_memory()
                memory_metric = f"peak traced memory={peak_bytes:,} B"
            else:
                memory_metric = (
                    "peak traced memory=unavailable (tracemalloc already active)"
                )

            print(
                f"{label}: {result} | elapsed={wall_ms:.3f} ms"
                f" | CPU time={cpu_ms:.3f} ms | {memory_metric}"
            )
            del result
    finally:
        if owns_memory_trace:
            tracemalloc.stop()
