import numpy as np

def softmax(vec):
    e = np.exp(vec)                
    return e / e.sum(axis=1, keepdims=True)  

def self_attention(Q, K, V):
    sqrt_d = np.sqrt(Q.shape[-1])
	return softmax((Q @ K.T)/sqrt_d) @ V

def compute_qkv(X, W_q, W_k, W_v):
    return X @ W_q, X @ W_k, X @ W_v
