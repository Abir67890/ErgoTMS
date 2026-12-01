
from api.pipeline import process

def demo():
    angles = {
        "trunk": 30,
        "shoulder": 45,
        "elbow": 90
    }

    print(process(angles))

if __name__ == "__main__":
    demo()
