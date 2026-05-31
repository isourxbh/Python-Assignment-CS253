import numpy as np

# function for convolution
def apply_filter(image, kernel):
    h, w = image.shape
    kh, kw = kernel.shape
    # zero padding of size 1
    p = np.zeros((h + 2, w + 2))
    p[1:h+1, 1:w+1] = image
    
    out = np.zeros((h, w))
    
    # performing convolution
    for i in range(h):
        for j in range(w):
            r = p[i:i+kh, j:j+kw]
            out[i, j] = np.sum(r * kernel)

    return np.clip(out, 0, 255).astype(int)

if __name__ == "__main__":
    img = np.array([
        [10, 10, 10],
        [10, 50, 10],
        [10, 10, 10]
    ])
    ker = np.array([
        [-1, -1, -1],
        [-1,  8, -1],
        [-1, -1, -1]
    ])
    print(apply_filter(img, ker))
