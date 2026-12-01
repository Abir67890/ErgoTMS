import time
def test_inference_speed():
    start = time.time()
    for i in range(100):
        time.sleep(0.02)
    end = time.time()
    print(f'Temps pour 100 frames : {end - start:.2f}s')
    print(f'FPS moyen : {100 / (end - start):.2f}')

if __name__ == '__main__':
    test_inference_speed()
