import numpy as np

def replay_buffer_sample(buffer: list, batch_size: int, seed: int) -> list:
    """
    Returns a deterministic sample of transitions.
    """
    rng = np.random.RandomState(seed)
    indices = rng.choice(len(buffer), batch_size, replace=False)
    return [buffer[i] for i in indices]