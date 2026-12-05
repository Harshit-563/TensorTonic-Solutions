import torch

def input_gate(
    h_prev: torch.Tensor,
    x_t: torch.Tensor,
    W_i: torch.Tensor,
    b_i: torch.Tensor,
    W_c: torch.Tensor,
    b_c: torch.Tensor,
) -> dict:
    z = torch.cat([h_prev, x_t], dim=-1)

    input_gate = torch.sigmoid(z @ W_i.T + b_i)
    candidate_state = torch.tanh(z @ W_c.T + b_c)

    return {
        "input_gate": input_gate,
        "candidate_state": candidate_state,
    }