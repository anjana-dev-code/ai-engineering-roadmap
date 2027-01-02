import math

def softmax(logits, T=1.0):
    scaled = [x / T for x in logits]
    exps = [math.exp(x) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]

def top_p(words, probs, p=0.9):
    pairs = sorted(zip(words, probs), key=lambda x: x[1], reverse=True)
    kept, running = [], 0
    for word, prob in pairs:
        kept.append((word, prob))
        running += prob
        if running >= p:
            break
    return [(w, round(pr / running, 3)) for w, pr in kept]

words = ["chai", "coffee", "juice"]
logits = [2, 1, 0]

for T in [0.5, 1.0, 2.0]:
    probs = softmax(logits, T)
    print(T, [round(x, 3) for x in probs])

print(top_p(words, softmax(logits), 0.9))