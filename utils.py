import imageio.v3 as iio
import os

def save_gif(frames_dir, 
            filepath, 
            exclude=False,
            fps=30):
    filelist = sorted([f for f in os.listdir(frames_dir) 
                if f.endswith(('png', 'jpg', 'jpeg'))])

    frames = [iio.imread(os.path.join(frames_dir, name)) 
              for name in filelist]
    # duration em ms
    iio.imwrite(filepath, frames, duration=1/fps, loop=0) 
    if exclude:
        print("Excluindo frames originais")
        for filename in filelist:
            os.remove(os.path.join(frames_dir, filename))
