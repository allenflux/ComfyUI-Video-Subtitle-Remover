"""Additional memory estimates for subtitle remover image and mask processing."""

import torch

from comfy import memory_management, model_management


def tensor_bytes(tensor):
    return tensor.numel() * tensor.element_size()


def check_allocation(required_bytes, device, operation):
    target = torch.device(device)
    if target.type == "meta" or required_bytes <= 0:
        return

    cpu_checked = False
    if target.type in {"cpu", "mps"}:
        preflight = getattr(memory_management, "check_cpu_allocation", None)
        if preflight is not None:
            preflight(required_bytes, torch.device("cpu"), operation)
            cpu_checked = True
    if target.type == "cpu" and cpu_checked:
        return

    available = model_management.get_free_memory(target)
    recommended = getattr(torch.mps, "recommended_max_memory", None)
    if target.type == "mps" and recommended is not None:
        process_budget = recommended() - torch.mps.driver_allocated_memory()
        available = min(available, process_budget)
    budget = max(0, available) * 9 // 10
    if required_bytes > budget:
        raise RuntimeError(
            f"{operation} needs {required_bytes / 2**20:.1f} MiB on {target}, "
            f"but only {budget / 2**20:.1f} MiB is available for additional work. "
            "Reduce the resolution or number of frames and try again."
        )
