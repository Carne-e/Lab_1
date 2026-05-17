import cv2
import numpy as np
import random

def create_permutation_table(num_blocks, seed):
    random.seed(seed)
    permutation = list(range(num_blocks))
    random.shuffle(permutation)
    return permutation

def process_image(image_path, rows, cols, seed, mode='encrypt'):
    # Завантаження зображення
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Не вдалося завантажити зображення за шляхом: {image_path}")

    height, width, channels = img.shape
    
    # Обчислення розміру одного блоку
    block_h = height // rows
    block_w = width // cols
    
    # Обрізаємо зображення, щоб воно ідеально ділилося на блоки
    img = img[:block_h * rows, :block_w * cols]
    
    #Розбиваємо зображення на блоки 
    blocks = []
    for i in range(rows):
        for j in range(cols):
            block = img[i * block_h : (i + 1) * block_h, 
                        j * block_w : (j + 1) * block_w]
            blocks.append(block)
            
    num_blocks = rows * cols
    
    #Генеруємо таблиці перестановок за допомогою ключа
    permutation = create_permutation_table(num_blocks, seed)
    
    # Масив для збереження блоків
    processed_blocks = [None] * num_blocks
    
    #Перемішуємо або відновлюємо
    if mode == 'encrypt':
        for i in range(num_blocks):
            processed_blocks[i] = blocks[permutation[i]]
    elif mode == 'decrypt':
        for i in range(num_blocks):
            processed_blocks[permutation[i]] = blocks[i]
    else:
        raise ValueError("Режим має бути 'encrypt' або 'decrypt'")

    #Збираємо блоки назад у ціле зображення
    row_images = []
    for i in range(rows):
        row_start = i * cols
        row_end = row_start + cols
        row_img = np.hstack(processed_blocks[row_start:row_end])
        row_images.append(row_img)
        
    final_image = np.vstack(row_images)
    
    return final_image


if __name__ == "__main__":
    INPUT_IMAGE = "input.jpg"    
    ENCRYPTED_IMAGE = "encrypted.jpg"
    DECRYPTED_IMAGE = "decrypted.jpg"
    
    ROWS = 12    
    COLS = 16   
    SEED = 44257 
    
    try:
        #Шифрування
        print("Шифрування зображення...")
        encrypted = process_image(INPUT_IMAGE, ROWS, COLS, SEED, mode='encrypt')
        cv2.imwrite(ENCRYPTED_IMAGE, encrypted)
        print(f"Зашифроване зображення збережено як {ENCRYPTED_IMAGE}")
        
        #Розшифрування
        print("Розшифрування зображення...")
        decrypted = process_image(ENCRYPTED_IMAGE, ROWS, COLS, SEED, mode='decrypt')
        cv2.imwrite(DECRYPTED_IMAGE, decrypted)
        print(f"Розшифроване зображення збережено як {DECRYPTED_IMAGE}")
        
    except Exception as e:
        print(f"Помилка: {e}")