# random_demo.py
import random

def demo_basico():
    print("=== Números aleatorios básicos ===")
    print("5 floats en [0,1):", [random.random() for _ in range(5)])
    print("5 enteros 1..10:", [random.randint(1, 10) for _ in range(5)])
    print("5 uniformes -5..5:", [random.uniform(-5, 5) for _ in range(5)])

    items = list("ABCDEFGHIJ")
    print("Elección aleatoria:", random.choice(items))
    random.shuffle(items)
    print("Lista mezclada:", items)
    print("Muestra (3 elementos):", random.sample(items, 3))
    print()

def demo_seed():
    print("=== Reproducibilidad con seed ===")
    random.seed(12345)
    seq1 = [random.random() for _ in range(5)]
    random.seed(12345)
    seq2 = [random.random() for _ in range(5)]
    print("Secuencia 1:", seq1)
    print("Secuencia 2 (misma seed):", seq2)
    print("¿Iguales?", seq1 == seq2)
    print()

def demo_mitos_y_seguridad():
    print("=== Seguridad/cryptografía ===")
    print("random no es seguro para criptografía. Para eso usar 'secrets'.")
    import secrets
    print("Ejemplo (número seguro 0..99):", secrets.randbelow(100))
    print()

if __name__ == "__main__":
    demo_basico()
    demo_seed()
    demo_mitos_y_seguridad()
