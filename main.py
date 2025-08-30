import os
from PIL import Image, ImageDraw
from star import Star

BLACK = (0, 0, 0)
WIDTH = 720
HEIGHT = 1280
NUM_STARS = 50
NUM_FRAMES = 300

def save_gif(frames_dir, 
            output_dir, 
            exclude=False,
            fps=30):
    filelist = sorted([f for f in os.listdir(frames_dir) 
                if f.endswith(('png', 'jpg', 'jpeg'))])

    frames = [Image.open(os.path.join(frames_dir, name)) 
              for name in filelist]
    frames[0].save(
    os.path.join(output_dir, "universo.gif"),
        save_all=True,
        append_images=frames[1:],
        duration=1/fps,  # 500 milliseconds per frame
        loop=0  # Loop indefinitely
    )
    if exclude:
        print("Excluindo frames originais")
        for filename in filelist:
            os.remove(os.path.join(frames_dir, filename))

def main(output_dir:str):
    if not os.path.exists(outdir_dir):
        os.makedirs(outdir_dir, exist_ok=True)

    stars = [Star.create_random_star(WIDTH, HEIGHT) 
             for i in range(NUM_STARS)]
    
    for frame_idx in range(NUM_FRAMES):
        bounds = (WIDTH, HEIGHT)
        img = Image.new("RGB", bounds, BLACK)
        drawer = ImageDraw.Draw(img)
        for star in stars:
            star.draw(drawer)
            star.update_position(bounds)
        img.save(os.path.join(output_dir, f"{frame_idx:04d}.png"))
    print("Animação finalizada")
    print("Gerando gif...")
    gifs_dir = "runs/gifs"
    save_gif(output_dir, gifs_dir, exclude=False)
    print(f"Gif salvo em {gifs_dir}")

if __name__ == '__main__':
    outdir_dir = "runs/frames"
    main(outdir_dir)