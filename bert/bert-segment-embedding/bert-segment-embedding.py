import torch

def bert_embeddings(token_ids: torch.Tensor, segment_ids: torch.Tensor,
                    token_embeddings: torch.Tensor, position_embeddings: torch.Tensor,
                    segment_embeddings: torch.Tensor) -> torch.Tensor:
    """
    Returns the BERT input embeddings with shape (B, S, H)
    and the dtype of token_embeddings.
    """
    B, S = token_ids.shape

    token_emb = token_embeddings[token_ids]
    segment_emb = segment_embeddings[segment_ids]
    position_emb = position_embeddings[:S].unsqueeze(0)

    result = token_emb + segment_emb + position_emb

    return result.to(token_embeddings.dtype)